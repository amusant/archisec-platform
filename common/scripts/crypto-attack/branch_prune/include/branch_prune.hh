#include "workload_manager.hh"

//This tools limits assumption on implementation
//We can modfiy these here directly
namespace Branch_WorkloadHelper{
    using queue_data_ptr=void*;
    constexpr queue_data_ptr bad_queue_data_ptr=nullptr;

    using branch_queue_entry_t=std::pair<size_t,queue_data_ptr>;
    constexpr branch_queue_entry_t invalid_queue_entry=branch_queue_entry_t(0,nullptr);

    template <typename compare>
    using branch_queue_t=std::set<branch_queue_entry_t,compare>;

    template <typename compare>
    branch_queue_entry_t pop_from_branch_queue(branch_queue_t<compare>& queue,bool start);

    queue_data_ptr get_queue_data_ptr(branch_queue_entry_t& qe);
    size_t get_queue_prio(const branch_queue_entry_t& qe);

    template <typename compare>
    void push_to_branch_queue(branch_queue_t<compare>& queue,branch_queue_entry_t& qe);
    template <typename compare>
    void push_to_branch_queue(branch_queue_t<compare>& queue,queue_data_ptr data,size_t prio);
    bool is_queue_data_ptr_valid(queue_data_ptr d);
    inline bool is_queue_entry_valid(branch_queue_entry_t qe){
        return is_queue_data_ptr_valid(get_queue_data_ptr(qe));
    };
    template <typename compare>
    const branch_queue_entry_t front_branch_queue(branch_queue_t<compare>& queue,bool start);

    

}

class Branch_Workload: public Workload{

    protected:
    using queue_data_ptr=Branch_WorkloadHelper::queue_data_ptr;
    using branch_queue_entry_t=Branch_WorkloadHelper::branch_queue_entry_t;
    template <typename compare>
    using branch_queue_t=Branch_WorkloadHelper::branch_queue_t<compare>;

    branch_queue_t<Compare_prio> slow_branch_queue;
    std::mutex slow_branch_queue_mtx;

    std::atomic<size_t> threads_in_branch;

    WorkloadHelper::atomic_bool result_found;
    bool process_all_branch=true;

    std::atomic<size_t> branch_atomic_count;
    std::atomic<size_t> branch_atomic_depth;
    //statistics
    std::atomic<size_t> branch_done;
    size_t last_branch_done;//compare for delta
    size_t total_branch_done();


    struct thread_store_t{
        branch_queue_t<Compare_prio_reverse> fast_branch_queue;
        std::mutex fast_branch_mtx;
        void * score_ptr;
    };
    
    std::list<Branch_Workload::thread_store_t*> workload_thread_stores;
    public:
    //handling thread store
    

    std::list<Branch_Workload::thread_store_t*> my_thread_stores(){
        return workload_thread_stores;
    }
    WorkloadHelper::thread_store_t* create_thread_store(void) override;
    void delete_thread_store(WorkloadHelper::thread_store_t*) override;
    

    std::string workload_avancement_state(size_t last_called_sec)override;
    
    bool has_finished(void) const override;
    bool has_found_something(void) const override;

    void operator()() override;

    //branch reporting and prio
    size_t branch_depth();
    size_t branch_count() const;//Needed to validate finish



    //each thread as a fast branch queueu with its one branch


    inline thread_store_t& this_thread_store(){
        return *(thread_store_t*)manager->this_thread_store();
    }

    protected:
    //branch toolkit
    queue_data_ptr popBranch();
    queue_data_ptr popFastBranch();
    queue_data_ptr popSlowBranch();
    void spawnBranch(queue_data_ptr args,size_t prio);
    void spawnSlowBranch(queue_data_ptr args,size_t prio);
    void spawnFastBranch(queue_data_ptr args,size_t prio);

    void shareBranch(size_t count);//share at max N branch with the SlowBranch queue

    //main branch function
    virtual bool branch_compute(queue_data_ptr args)=0;

    virtual void expunge_and_report();

    public:
    Branch_Workload();
    ~Branch_Workload(){

    }
};