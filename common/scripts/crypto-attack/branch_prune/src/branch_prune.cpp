#include "branch_prune.hh"
#include <cassert>
template <typename compare>
Branch_WorkloadHelper::branch_queue_entry_t
Branch_WorkloadHelper::pop_from_branch_queue(
    branch_queue_t<compare> &queue, bool start)
{
    if(queue.size()==0){
        return branch_queue_entry_t(0,nullptr);
    }
    if(start){
        return queue.extract(queue.begin()).value();
    }else{
        return queue.extract((++queue.crbegin()).base()).value();
    }
}
template <typename compare>
const Branch_WorkloadHelper::branch_queue_entry_t
 Branch_WorkloadHelper::front_branch_queue(branch_queue_t<compare>& queue,bool start){
    if(queue.size()==0){
        return branch_queue_entry_t(0,nullptr);
    }
     if(start){
        return *queue.cbegin();
    }else{
        return *queue.crbegin();
    }
}

template <typename compare>
void Branch_WorkloadHelper::push_to_branch_queue(branch_queue_t<compare> &queue, queue_data_ptr data, size_t prio)
{
    branch_queue_entry_t qe=branch_queue_entry_t(prio,data);
    Branch_WorkloadHelper::push_to_branch_queue(queue,qe);
}

template <typename compare>
void Branch_WorkloadHelper::push_to_branch_queue(branch_queue_t<compare> &queue,branch_queue_entry_t& qe)
{
    queue.insert(qe);
}

bool Branch_WorkloadHelper::is_queue_data_ptr_valid(queue_data_ptr d)
{
    return  d!=nullptr;
}

Branch_WorkloadHelper::queue_data_ptr Branch_WorkloadHelper::get_queue_data_ptr(branch_queue_entry_t& qe){
    return qe.second;
};
size_t Branch_WorkloadHelper::get_queue_prio(const branch_queue_entry_t& qe){
    return qe.first;
}


void Branch_Workload::operator()(){
    //main execution loop for the Workload
    queue_data_ptr args=Branch_WorkloadHelper::bad_queue_data_ptr;
    while((args=popSlowBranch())){
            do{
                //consume args
                threads_in_branch++;
                bool output=branch_compute(args);
                threads_in_branch--;
                WorkloadHelper::collapse_bool(result_found,output);
                //one branch has been called
                branch_done++;

                if(has_finished())return;//fast exit
            }while((args=popFastBranch()));
    }
}

void Branch_Workload::shareBranch(size_t count){
    std::list<branch_queue_entry_t> be_list{};
    branch_queue_entry_t be;
    thread_store_t& this_store=this_thread_store();
    if(count==0){
        return;//nothing to share
    }
    {
        //std::scoped_lock lock(this_store.fast_branch_mtx);
        if(this_store.fast_branch_queue.size()==0){
            return; //nothing to share
        }
        for(size_t i=0;i<count;i++){
            be=Branch_WorkloadHelper::pop_from_branch_queue(this_store.fast_branch_queue,false);
            if(Branch_WorkloadHelper::is_queue_entry_valid(be)){
                be_list.push_back(be);
            }else{
                break;//queue is now empty
            }
        }
    }
    if(be_list.size()==0){
        return;//nothing to share
    }
    {   
        //adding all the entry in our small list;
        std::scoped_lock lock(slow_branch_queue_mtx);
        for(auto it=be_list.begin(); it!=be_list.end();it++){
            Branch_WorkloadHelper::push_to_branch_queue(slow_branch_queue,*it);
        }
    }
}


#define FAST_BRANCH_MAX_SIZE_MEM_EQUILIBRUM 2000000
Branch_Workload::queue_data_ptr Branch_Workload::popFastBranch()
{
    branch_queue_entry_t qe=Branch_WorkloadHelper::invalid_queue_entry;
    thread_store_t& this_store=this_thread_store();
    bool reverse=this_store.fast_branch_queue.size()>FAST_BRANCH_MAX_SIZE_MEM_EQUILIBRUM;
    {
        //std::scoped_lock lock(this_store.fast_branch_mtx);
        qe=Branch_WorkloadHelper::pop_from_branch_queue(this_store.fast_branch_queue,reverse);
    }
    size_t prio=Branch_WorkloadHelper::get_queue_prio(qe);
    queue_data_ptr data=Branch_WorkloadHelper::get_queue_data_ptr(qe);

    if(Branch_WorkloadHelper::is_queue_data_ptr_valid(data)){
        branch_atomic_count--;
        //clever heurisitic
        if(prio>=branch_atomic_depth){
            branch_atomic_depth=prio/2;
        }
    }
    return data;
}


Branch_Workload::queue_data_ptr Branch_Workload::popSlowBranch(){
    branch_queue_entry_t qe;
    {
        std::scoped_lock lock(slow_branch_queue_mtx);
        qe=Branch_WorkloadHelper::pop_from_branch_queue(slow_branch_queue,true);
    }
    queue_data_ptr branch_out=Branch_WorkloadHelper::get_queue_data_ptr(qe);
    size_t prio=Branch_WorkloadHelper::get_queue_prio(qe);
    if(branch_out){//not nullptr
        branch_atomic_count--;
        //clever heuristic
        if(prio>=branch_atomic_depth){
            branch_atomic_depth=prio/2;
        }
    }
    return branch_out;
}

void Branch_Workload::spawnFastBranch(queue_data_ptr args,size_t prio){
    branch_queue_entry_t be;
    thread_store_t& this_store=this_thread_store();

    if(this_store.fast_branch_queue.size()>0){
        if(manager->starving()){
            //sharing a good branch with the other starving thread
            shareBranch(1);
        }
    }
    if(prio>branch_atomic_depth){
        branch_atomic_depth=prio;
    }
    branch_atomic_count++;
    {  
        //std::scoped_lock lock(this_store.fast_branch_mtx);
        Branch_WorkloadHelper::push_to_branch_queue(this_store.fast_branch_queue,args,prio);
    }
    return;
}

void Branch_Workload::spawnSlowBranch(queue_data_ptr args,size_t prio){


    if(prio>branch_atomic_depth){
        branch_atomic_depth=prio;
    }
    branch_atomic_count++;
    {  
        std::scoped_lock lock(slow_branch_queue_mtx);
        Branch_WorkloadHelper::push_to_branch_queue(slow_branch_queue,args,prio);
    }
    return;
}

size_t Branch_Workload::branch_count()const{
    return branch_atomic_count;
}

size_t Branch_Workload::branch_depth(){
    const branch_queue_entry_t qe=
    Branch_WorkloadHelper::front_branch_queue(slow_branch_queue,true);
    size_t slow_branch_depth=Branch_WorkloadHelper::get_queue_prio(qe);
    size_t branch_ato_depth=branch_atomic_depth;
    if(slow_branch_depth<branch_ato_depth)
        return slow_branch_depth;
    else
        return branch_ato_depth;
}
size_t Branch_Workload::total_branch_done(void){
    return branch_done;
}

std::string Branch_Workload::workload_avancement_state(size_t last_called_sec){
    std::stringstream ss;
    ss<<"depth:"<<branch_depth()<<","<<branch_depth()
                <<" branch_count: "<<branch_count()
                <<" total_done:"<<total_branch_done()
                //<<" branch_delta:"<<delta_branch_done()
                //<<" score:"<< score_str()
                //<<" delta:"<<score_delta_str()
                //<<" score_eta(s):"<<score_eta_s(last_called_sec)
                <<" result_found:"<< has_found_something()
                <<"\n";
    return ss.str();
}


bool Branch_Workload::has_finished(void) const
{
    return (has_found_something() && process_all_branch) || (threads_in_branch==0 && branch_count()==0);
}

bool Branch_Workload::has_found_something(void) const
{
    return WorkloadHelper::check_bool(result_found);
}

WorkloadHelper::thread_store_t *Branch_Workload::create_thread_store(void)
{
    Branch_Workload::thread_store_t *store=new Branch_Workload::thread_store_t;
    //store->fast_branch_queue=branch_queue_t<Compare_prio_reverse>();
    store->score_ptr=nullptr;
    workload_thread_stores.push_back(store);

    return store;
}

void Branch_Workload::delete_thread_store(WorkloadHelper::thread_store_t *_store)
{
    
    Branch_Workload::thread_store_t *store=(Branch_Workload::thread_store_t *)_store;
    {
        //std::scoped_lock lock(store->fast_branch_mtx);
        //transfering branches
        shareBranch(store->fast_branch_queue.size());
        //queue is supposed to be empty
        assert(store->fast_branch_queue.size()==0);
    }
    auto it=std::find(workload_thread_stores.begin(),workload_thread_stores.end(),store);
    if(it!=workload_thread_stores.end()){
        workload_thread_stores.remove(store);
    }
    delete store;
    //we have to the store
}

Branch_WorkloadHelper::queue_data_ptr Branch_Workload::popBranch()
{
    queue_data_ptr out=popFastBranch();
    if(Branch_WorkloadHelper::is_queue_data_ptr_valid(out)){
        return out;
    }
    out=popSlowBranch();
    return out;
}
void Branch_Workload::spawnBranch(queue_data_ptr args, size_t prio)
{
    spawnFastBranch(args,prio);
}

void Branch_Workload::expunge_and_report(){
    slow_branch_queue_mtx.lock();
    std::map<size_t,size_t> branch_counter;
    //reporting about branch in fligh
    Branch_WorkloadHelper::branch_queue_entry_t b;
    while(
        Branch_WorkloadHelper::is_queue_entry_valid(
            b=Branch_WorkloadHelper::pop_from_branch_queue(slow_branch_queue,true)
        )){
        if(branch_counter.find(b.first)==branch_counter.end()){
            branch_counter[b.first]=0;
        }
        branch_counter[b.first]+=1;
    }
    for(auto c:branch_counter){
        CVERBOSE<<"d("<<c.first<<"):"<<c.second<<std::endl;
    }
    slow_branch_queue_mtx.unlock();

}


Branch_Workload::Branch_Workload(){
    branch_atomic_count=0;
    branch_atomic_depth=0;
    branch_done=0;
    last_branch_done=0;
    threads_in_branch=0;
    result_found=0;   
}