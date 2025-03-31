#include <memory>
#include <vector>
#include <mutex>
#include <list>
#include <atomic>
#include <thread>
#include <cstdlib>
#include <iostream>
#include <string>
#include <chrono>
#include <thread>
#include "branch.hh"
#include "verbose.hh"
class Deleter{
void operator()(void*p){free(p);}
};

#define FAST_BRANCH_MAX_SIZE_MEM_EQUILIBRUM 2000000

class BranchAndPrune: public Branch{
    
    bool process_all_branch=true;

    std::mutex print_mtx;
    std::atomic<int> result_found;
    std::atomic<int> in_wait;
     std::atomic<size_t> in_run;
     std::atomic<size_t> initied_th;

    std::atomic<size_t> branch_atomic_count;
    std::atomic<size_t> branch_atomic_depth;
    //statistics
    std::atomic<size_t> branch_done;
    size_t last_branch_done;//compare for delta

    //threads
    std::vector<std::thread> th_vec;
    struct thread_store_t{
        branch_queue_t<Compare_prio_reverse> fast_branch;
         std::mutex fast_branch_mtx;
        void * score_ptr;
    };
    thread_local static thread_store_t* thread_local_store;
    std::map<std::thread::id,thread_store_t*>thread_store;
    std::mutex thread_store_mtx;

    void init_this_thread_store(){
        std::scoped_lock lock(thread_store_mtx);
        thread_store_t* ptr=new thread_store_t();
        
        //ptr->fast_branch=branch_queue_t<Compare_prio_reverse>();
        ptr->score_ptr=nullptr;

        thread_store[std::this_thread::get_id()]=ptr; 
        thread_local_store=ptr;
    }
    size_t branch_depth(){
        size_t d=Branch::branch_depth();
        //std::scoped_lock lock(thread_store_mtx);
        //for(auto it:get_thread_stores()){
        //    thread_store_t* local_it=it.second;
        //    std::scoped_lock lock(local_it->fast_branch_mtx);
        //    if(local_it->fast_branch.size()>0){
        //        auto nd=(__front_branch_queue(local_it->fast_branch,false));
        //        if(nd.first>d)
        //            d=nd.first;
        //    }
        //}
        size_t nd=branch_atomic_depth;
        if(nd>d)
            d=nd;
        return d;
     }
    size_t branch_count()const{
        //std::scoped_lock lock(thread_store_mtx);
        //size_t c=Branch::branch_count();
        //for(auto it:get_thread_stores()){
        //    thread_store_t* local_it=it.second;
        //    std::scoped_lock lock(local_it->fast_branch_mtx);
        //    c+=local_it->fast_branch.size();
        //}
        //return c;
        return branch_atomic_count;
    }
    protected:
    const std::map<std::thread::id,thread_store_t*>& get_thread_stores(){
        std::scoped_lock lock(thread_store_mtx);
        return thread_store;
    }

    thread_store_t& this_thread_store(){
        return *thread_local_store;
    }
    
    protected:
    void* popFastBranch(){
        
        queue_entry_t qe;void* branch_out;

        bool reverse=this_thread_store().fast_branch.size()>FAST_BRANCH_MAX_SIZE_MEM_EQUILIBRUM;
        {
            //std::scoped_lock lock(this_thread_store().fast_branch_mtx);
            qe=__pop_from_branch_queue(this_thread_store().fast_branch,reverse);
            branch_out=qe.second;
        }
        if(branch_out){//not nullptr
            branch_atomic_count--;
            //clever heurisitic
            if(qe.first>=branch_atomic_depth){
                branch_atomic_depth=qe.first/2;
            }
        }
        return branch_out;
    }
    virtual void* popBranch()override{
        //void* args=popFastBranch();
        //if(args){
        //    return args;
        //}
        queue_entry_t qe=_popBranch();
        void* branch_out=qe.second;
        if(branch_out){//not nullptr
            branch_atomic_count--;
            //clever 
            if(qe.first>=branch_atomic_depth){
                branch_atomic_depth=qe.first/2;
            }
        }
        return branch_out;
    }
    void _spawnBranch(void* args,size_t prio)override{
        branch_atomic_count++;
        Branch::_spawnBranch(args,prio);
        if(prio>branch_atomic_depth){
            branch_atomic_depth=prio;
        }
    }
    virtual void spawnBranch(void* args,size_t prio)override{
        queue_entry_t be;
        if(this_thread_store().fast_branch.size()>0){
            if(in_wait>0){
                //sharing a good branch with the other starving thread
                {
                    //std::scoped_lock lock(this_thread_store().fast_branch_mtx);
                    be=__pop_from_branch_queue(this_thread_store().fast_branch,false);
                }
                size_t tmp=branch_atomic_depth;
                _spawnBranch(be.second,be.first);
                //reversing effect
                branch_atomic_count--;
                branch_atomic_depth=tmp;
                //return;
            }
        }
        if(prio>branch_atomic_depth){
            branch_atomic_depth=prio;
        }
        branch_atomic_count++;
        {  
            //std::scoped_lock lock(this_thread_store().fast_branch_mtx);
            __push_to_branch_queue(this_thread_store().fast_branch,prio,args);
        }
        return;
    }

    using unique_arg_ptr=std::unique_ptr<void,Deleter>;
    public:
    BranchAndPrune():Branch(){
        result_found=0;
        in_run=0;
        in_wait=0;
        initied_th=0;
        branch_done=0;
        last_branch_done=0;
        branch_atomic_count=0;
        branch_atomic_depth=0;
    }
    ~BranchAndPrune(){
        for(size_t i=0;i<th_vec.size();i++){
            th_vec[i].join();
        }
    };
    protected:
    virtual std::string score(){
        return "";
    };
    virtual std::string score_delta(void){
        return "";
    }

    virtual double score_eta_s([[maybe_unused]] double s){
        return 0.0;
    }
    
    bool _DEBUG;
    virtual bool operator ()(void*){
        return true;//can be called when destructing object
    };
    void print_message(std::string s){
            print_mtx.lock();
            CVERBOSE<<s;
            print_mtx.unlock();
    }
    template<typename Arg>
    void _print(Arg arg){
        CVERBOSE<<arg;
    }

    private:
    template<typename ...Args,typename Arg>
    void _print(Arg arg,Args ...args){
        CVERBOSE<<arg;
        _print(args...);
    }
    protected:
    template<typename ...Args>
    void print(Args ...args){
        print_mtx.lock();
        _print(args...);
        print_mtx.unlock();
    }
    
    private:
    template<typename Arg>
    void _print_err(Arg arg){
        verbose::cerr()<<arg;
    }
    template<typename ...Args,typename Arg>
    void _print_err(Arg arg,Args ...args){
        verbose::cerr()<<arg;
        _print_err(args...);
    }
    protected:
    template<typename ...Args>
    void print_err(Args ...args){
        print_mtx.lock();
        _print_err(args...);
        print_mtx.unlock();
    }

    #define PRINT_DBG if( _DEBUG)print
    public:
    bool compute_finished(void)const{
        return result_found&&!process_all_branch;
    }
    void compute_loop(void){
        void* args=nullptr;
        while((args=popBranch())){
                do{
                    //consume args
                    std::atomic_fetch_or(&result_found,(*this)(args)?0xffff:0);
                    //one branch has been called
                    branch_done++;

                    if(compute_finished())return;
                }while((args=popFastBranch()));
        }
    }
    void thread_loop(size_t i){
        using namespace std::chrono_literals;
        std::this_thread::sleep_for(i*1ms);
        init_this_thread_store();
        
        //std::cout<<"thread_launched:"<<i<<std::endl;
        initied_th++;
        //std::cout<<"thread started:"<<i<<std::endl;
        do{
            in_run++;
            compute_loop();
            in_run--;
            in_wait++;
            
            std::this_thread::sleep_for(1ms);
            in_wait--;
        }while(!finish());
        
    }
    size_t total_branch_done()const{
        return branch_done;
    }
    size_t delta_branch_done(){
        size_t bd=branch_done;
        size_t delta=bd-last_branch_done;
        last_branch_done=bd;
        return delta;
    }

    void close_threads(){
        std::atomic_fetch_or(&result_found,0xffff);
    }
    void thread_monitoring_message(void){
        print_err("depth:",branch_depth(),",",Branch::branch_depth(),
                " branch_count: ",branch_count(),
                " total_done:",total_branch_done(),
                " branch_delta:",delta_branch_done(),
                " in_wait:",int(in_wait),
                " in_run:",int(in_run),
                " score:", score(),
                " delta:",score_delta(),
                " score_eta(s):",score_eta_s(5),
                " result_found:", bool(result_found),
                "\n");
    }
    void thread_monitoring_finish_message(void){
            print_err("END: depth:",branch_depth(),",",Branch::branch_depth(),
                " branch_count: ",branch_count(),
                " total_done:",total_branch_done(),
                " in_wait:",int(in_wait),
                " in_run:",int(in_run),
                " score:", score(),
                " result_found:", bool(result_found),
                "\n");
    }
    bool solve_single_thread(void){
        using namespace std::chrono_literals;
        init_this_thread_store();
        do{
            in_run++;
            compute_loop();
            in_run--;
            in_wait++;
            in_wait--;
        }while(!finish());
        thread_monitoring_finish_message();
        return result_found;
    }
    bool solve(size_t thread_count,bool debug=false){
        using namespace std::chrono_literals;
        _DEBUG=debug;
        if(thread_count==0){
            print_err("SINGLE THREAD MODE\n");
            return solve_single_thread();
        }
        for(size_t i=0;i<thread_count;i++){
            th_vec.push_back(std::thread([this,i](){
                this->thread_loop(i);
                /*std::cout<<"thread closed:"<<i<<std::endl;*/
                }));
        }

        while(initied_th<thread_count){std::this_thread::sleep_for(1s);};
        while(!finish()){
            thread_monitoring_message();
            std::this_thread::sleep_for(5s);
        }
         //std::cout<<"waiting threads:"<<std::endl;
        //for(size_t i=0;i<th_vec.size();i++){
        //    std::cout<<"thread "<<i<<th_vec[i].joinable()<<th_vec[i].get_id()<<"joined"<<std::endl;
        //    th_vec[i].join();
        //    
        //}
        thread_monitoring_finish_message();
    
        return result_found;
    }
    bool finish(){
        //return true if the solver finish correctly
        return ((result_found && !process_all_branch) || (in_run==0 && branch_count()==0));
    };
};

//bool BranchAndPrune::_DEBUG=true;