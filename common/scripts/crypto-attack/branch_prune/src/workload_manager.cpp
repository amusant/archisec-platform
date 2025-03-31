#include "workload_manager.hh"

thread_local WorkloadHelper::thread_store_t* WorkloadManager::thread_local_store=nullptr;
bool WorkloadHelper::check_bool(const WorkloadHelper::atomic_bool& ato){
    return (bool)ato;
}

WorkloadHelper::atomic_bool& WorkloadHelper::collapse_bool(WorkloadHelper::atomic_bool& ato,bool b){
    std::atomic_fetch_or(&ato,b?0xffff:0);
    return ato;
}

void WorkloadHelper::reset_bool(atomic_bool &ato)
{
    ato=0;
}

bool WorkloadManager::has_finished()
{
    return ( compute_until_mode == ANY_HAS_FOUND && any_has_found()) || all_has_finished();
}

bool WorkloadManager::all_has_finished(){
    bool out=true;
    //std::scoped_lock lock(workload_mtx);
    for(auto w:workload_list){
        out&=w->has_finished();
    }
    return out;
}

bool WorkloadManager::any_has_found(){
    bool out=false;
    //std::scoped_lock lock(workload_mtx);
    for(auto w:workload_list){
        out|=w->has_found_something();
    }
    return out;
}
bool WorkloadManager::stop_compute(){
    return (has_finished());//TODO FORCE STOP
}

void WorkloadManager::init_this_thread_store(Workload* work){
    std::scoped_lock lock(thread_store_mtx);
    if(work==nullptr){//defautlt init 
        thread_store[std::this_thread::get_id()]=nullptr;
        return;
    }
    if (thread_store[std::this_thread::get_id()]!=nullptr){
        throw std::runtime_error("Thread store double initialization");
    }
    void* ptr=work->create_thread_store();
    thread_store[std::this_thread::get_id()]=ptr;
    thread_local_store=ptr;
}

void WorkloadManager::clean_this_thread_store(Workload* work){
    std::scoped_lock lock(thread_store_mtx);
    void* store=thread_store[std::this_thread::get_id()];
    work->delete_thread_store(store);
    thread_store[std::this_thread::get_id()]=nullptr;
}

void WorkloadManager::close_threads(){
    for(size_t i=0;i<th_vec.size();i++){
        th_vec[i].join();
    }
    th_vec.clear();
}

void WorkloadManager::run(size_t thread_count){
    using namespace std::chrono_literals;
    if(thread_count==0){
        print_err("SINGLE THREAD MODE\n");
        return run_single_thread();
    }
    for(size_t i=0;i<thread_count;i++){
        th_vec.push_back(std::thread([this,i](){
            this->thread_loop(i);
            /*std::cout<<"thread closed:"<<i<<std::endl;*/
            }));
    }

    while(initied_th<thread_count){std::this_thread::sleep_for(1s);};
    while(!has_finished()){
        thread_monitoring_message();
        std::this_thread::sleep_for(5s);
    }

    thread_monitoring_finish_message();
    close_threads();
    return;
}

bool WorkloadManager::is_running()
{
    return th_vec.size()>0;
}



void WorkloadManager::thread_loop(size_t i){
    using namespace std::chrono_literals;
    bool _stop_compute=false;
    initied_th++;
    std::this_thread::sleep_for(i*1ms);
    init_this_thread_store(nullptr);//reset thread store
    do{
        in_run++;
        compute_loop();
        in_run--;
        in_wait++;
        std::this_thread::sleep_for(1ms);
        _stop_compute=stop_compute();
        in_wait--;
    }while(!_stop_compute);
}

void WorkloadManager::run_single_thread(void)
{
    init_this_thread_store(nullptr);//reset thread store
    do{
        in_run++;
        compute_loop();
        in_run--;
        in_wait++;
        thread_monitoring_message();
        in_wait--;
    }while(!stop_compute());
    thread_monitoring_finish_message();
}


void WorkloadManager::compute_loop(void){
    //acquire a Workload
    workload_mtx.lock();
    for(auto w_it=workload_list.begin(); w_it!=workload_list.end();w_it++){
        Workload* w_ptr=*w_it;
        workload_mtx.unlock();

        if(!w_ptr->has_finished()){
            compute_workload_loop(w_ptr);
            //testing next workload (avoid thread being stuck on the same workload)
        }

        workload_mtx.lock();
    }
    workload_mtx.unlock();
    
}

void WorkloadManager::compute_workload_loop(Workload* w_ptr){
    std::thread::id t_id=std::this_thread::get_id();
    //did we find a suitable workload
    if(!w_ptr)
        return;//exiting if not found
    
    //we have a workload
    //preparing it associated thread store
    init_this_thread_store(w_ptr);
    {
        std::scoped_lock lock(w_ptr->thread_ids_mtx);
        w_ptr->thread_ids.push_back(t_id);
    }
    (*w_ptr)();//calling the function (workload will keep the thread as long as it can feed it)

    //remove id from the work thread_ids
    //auto it=std::find(w_ptr->thread_ids.begin(),w_ptr->thread_ids.end(),t_id);
    {
        std::scoped_lock lock(w_ptr->thread_ids_mtx);
        w_ptr->thread_ids.remove(t_id);
        WorkloadHelper::collapse_bool(w_ptr->has_been_accessed,true);
    }
    clean_this_thread_store(w_ptr);
    //recovering our thread
    return;
}

void WorkloadManager::thread_monitoring_message(){
    //print the avancement message for each workload
    print_err("Wokload manager:",
    " in_wait:",int(in_wait),
    " in_run:",int(in_run),":\n");
    int i=0;
    for(auto w:workload_list){
        if(w->thread_ids.size()>0 || 
        WorkloadHelper::check_bool(w->has_been_accessed)){
            print_err("WL(",i,")",w->workload_avancement_state(5));
            //resetint because tracking is not needed
            WorkloadHelper::reset_bool(w->has_been_accessed);
        }
        i++;
    }
}

void WorkloadManager::thread_monitoring_finish_message(void)
{
    thread_monitoring_message();
}


WorkloadManager::WorkloadManager(COMPUTE_UNTIL_MODE compute_until){
    compute_until_mode=compute_until;
    in_run=0;
    in_wait=0;
    initied_th=0;
}
template<typename ForwardIt>
WorkloadManager::WorkloadManager(COMPUTE_UNTIL_MODE compute_until,ForwardIt begin,  ForwardIt end):
    WorkloadManager(compute_until){
    for(auto w=begin;w<end;w++){
        add_workload(w);
    }
}
WorkloadManager::~WorkloadManager()
{
    if(is_running()){
        print_err("WORLKOAD MANAGER DELETED WHILE RUNNING");
        close_threads();
    }
    retire_workloads();
    

}
void WorkloadManager::add_workload(Workload *work)
{
    
    std::scoped_lock lock(workload_mtx);
    //if (std::find(workload_list.begin(),workload_list.end(),work)==workload_list.end()){
        workload_list.push_back(work);
    //}
    work->manager=this;
}

void WorkloadManager::retire_workloads()
{
    std::scoped_lock lock(workload_mtx);
    if(is_running())
        return;
    for(auto w:workload_list){
        delete w;
    }
    workload_list.clear();
}

std::list<Workload *> WorkloadManager::list_workloads(bool only_found)
{
    std::list<Workload *> out_list;
    std::scoped_lock lock(workload_mtx);
    for(auto w:workload_list){
        if(!only_found || w->has_found_something()){
            out_list.push_back(w);
        }
    }
    for(auto w:finished_workloads){
        if(!only_found || w->has_found_something()){
            out_list.push_back(w);
        }
    }
    return out_list;
}

template<typename Arg>
void  WorkloadManager::_print(Arg arg){
    CVERBOSE<<arg;
}
template<typename ...Args,typename Arg>
void  WorkloadManager::_print(Arg arg,Args ...args){
    CVERBOSE<<arg;
    _print(args...);
}

template<typename Arg>
void  WorkloadManager::_print_err(Arg arg){
    verbose::cerr()<<arg;
}
template<typename ...Args,typename Arg>
void WorkloadManager::_print_err(Arg arg,Args ...args){
    verbose::cerr()<<arg;
    _print_err(args...);
}



template<typename ...Args>
void WorkloadManager::print_err(Args ...args){
    print_mtx.lock();
    _print_err(args...);
    print_mtx.unlock();
}
template<typename ...Args>
void WorkloadManager::print(Args ...args){
    print_mtx.lock();
    _print(args...);
    print_mtx.unlock();
}
void WorkloadManager::print_message(std::string s){
    print_mtx.lock();
    CVERBOSE<<s;
    print_mtx.unlock();
}

void Workload::operator()()
{
    CVERBOSE<<"Incomplete workload"<<std::endl;
}

