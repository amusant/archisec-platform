#include <mutex>
#include <queue>
#include <vector>
#include <map>
#include <set>
#include <deque>
#include <atomic>
#include <thread>
#include <iterator>
#include "verbose.hh"
class Compare_prio{
    public:
    bool operator()(std::pair<size_t,void*> p0,std::pair<size_t,void*> p1)const{
        return p0.first<=p1.first;}
};
class Compare_prio_reverse{
    public:
    bool operator()(std::pair<size_t,void*> p0,std::pair<size_t,void*> p1)const{
        return p0.first>=p1.first;}
};

namespace WorkloadHelper{
    using thread_store_t=void;
    using atomic_bool=std::atomic<int>;
    atomic_bool& collapse_bool(atomic_bool& ato, bool b);
    bool check_bool(const atomic_bool& ato);
    void reset_bool(atomic_bool& ato);
};
class WorkloadManager;
class Workload{
    WorkloadHelper::atomic_bool result_found;
    public:
    const WorkloadManager* manager;
    std::mutex thread_ids_mtx;
    std::list<std::thread::id> thread_ids;

    //this is used to track which workload need to be reported to user
    WorkloadHelper::atomic_bool has_been_accessed;

    virtual std::string workload_avancement_state(size_t last_called_sec)=0;
    virtual WorkloadHelper::thread_store_t* create_thread_store()=0;
    virtual void delete_thread_store(WorkloadHelper::thread_store_t*)=0;
    virtual void operator()();//exit if no work available
    virtual bool has_finished(void)const{return true;};//report if workload has finished
    
    //report if workload has successfully found something
    //this has not effect to workload selection
    virtual bool has_found_something(void) const{return false;};
    Workload(){
        result_found=0;
    };
    virtual ~Workload(){};
};

class WorkloadManager{
    public:
    enum COMPUTE_UNTIL_MODE{
        ALL_HAS_FINISHED=0,
        ANY_HAS_FOUND=1,
    };
    private:
    enum COMPUTE_UNTIL_MODE compute_until_mode;

    std::list<Workload*> workload_list;
    std::list<Workload*> finished_workloads;
    std::mutex workload_mtx;
     //threads
    std::vector<std::thread> th_vec;

    //Thread local store
    //thread have a local storage for FAST private access (not shared with others)
    thread_local static WorkloadHelper::thread_store_t* thread_local_store;
    std::mutex thread_store_mtx;
    std::map<std::thread::id,WorkloadHelper::thread_store_t*>thread_store;
    void init_this_thread_store(Workload* work);
    void clean_this_thread_store(Workload* work);
    public:
    inline WorkloadHelper::thread_store_t* this_thread_store()const{
            return thread_local_store;
    }
    bool starving() const{return in_wait>0;};//report when threads are starving
    //this can be used by workload to split the works more for multiple threads


    void* get_thread_store(int thread_id);

    void thread_loop(size_t i);
    
    private:
    void run_single_thread(void);
    void compute_loop(void);
    void compute_workload_loop(Workload* w_ptr);

    //Tracking multi thread state
    std::atomic<size_t> initied_th;
    std::atomic<size_t> in_wait;
    std::atomic<size_t> in_run;

    public:
    void run(size_t thread_count);//exit when has_finished() become true
    
    bool is_running();
    bool has_finished();
    bool all_has_finished();//check all workload have been completed
    bool any_has_found();//take into account workload having found something
    bool stop_compute();//force thread to close either because of has_finished or because they are forced


    WorkloadManager(COMPUTE_UNTIL_MODE compute_until);
    template<typename ForwardIt>
    WorkloadManager(COMPUTE_UNTIL_MODE compute_unti,ForwardIt begin,  ForwardIt end);

    ~WorkloadManager();

    void add_workload(Workload* work);

    //delete all workloads
    void retire_workloads();
    //list all workloads
    std::list<Workload*> list_workloads(bool only_found);

    void close_threads();//closes all thread

    private:
    //HELPER FUNCTION
    void thread_monitoring_message(void);//call to print a monitoring message
    void thread_monitoring_finish_message(void);

    std::mutex print_mtx;
    
    //message handling
    template<typename Arg>
    void _print(Arg arg);
    private:
    template<typename ...Args,typename Arg>
    void _print(Arg arg,Args ...args);
    private:
    template<typename Arg>
    void _print_err(Arg arg);
    template<typename ...Args,typename Arg>
    void _print_err(Arg arg,Args ...args);
    public:
    //KEY functions for message handling
    template<typename ...Args>
    void print_err(Args ...args);
    template<typename ...Args>
    void print(Args ...args);
    void print_message(std::string s);
};

