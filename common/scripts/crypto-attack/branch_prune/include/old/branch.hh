#include <mutex>
#include <queue>
#include <vector>
#include <map>
#include <set>
#include <deque>
#include "verbose.hh"
//#include <boost/heap/priority_queue.hpp>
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
class Branch{
    protected:
    using queue_entry_t=std::pair<size_t,void*>;
    template <typename compare>
    using branch_queue_t=
    std::set<queue_entry_t,compare>;

    private:
    branch_queue_t<Compare_prio> scheduled_branch;
    std::mutex schedule_mtx;

    public:
    template <typename compare>
    queue_entry_t __pop_from_branch_queue(branch_queue_t<compare>& queue,bool start){
        if(queue.size()==0){
            return queue_entry_t(0,nullptr);
        }
        if(start){
            return queue.extract(queue.begin()).value();
        }else{
            return queue.extract((++queue.crbegin()).base()).value();
        }
    }
    template <typename compare>
    const queue_entry_t __front_branch_queue(branch_queue_t<compare>& queue,bool start){
        if(queue.size()==0){
            return queue_entry_t(0,nullptr);
        }
         if(start){
            return *queue.cbegin();
        }else{
            return *queue.crbegin();
        }
    }

    template <typename compare>
    void __push_to_branch_queue(branch_queue_t<compare>& queue,size_t prio,void* branch){
        queue.insert(queue_entry_t(prio,branch));
    }
    private:
    std::pair<size_t, void*> __popBranch(){
        return __pop_from_branch_queue(scheduled_branch,true);
    }

    protected:
    Branch():scheduled_branch(),schedule_mtx(){
        
    }
    ~Branch(){

    }
    size_t branch_count(){
        return scheduled_branch.size();
    }
    size_t branch_depth(){
        std::scoped_lock lock(schedule_mtx);
        size_t out=__front_branch_queue(scheduled_branch,true).first;
        return out;
    }
    virtual void _spawnBranch(void* args,size_t prio){
        std::scoped_lock lock(schedule_mtx);
        __push_to_branch_queue(scheduled_branch,prio,args);
    }
    virtual void spawnBranch(void* args,size_t prio){
        _spawnBranch(args,prio);
    }

    std::pair<size_t, void*> _popBranch(){
        std::scoped_lock lock(schedule_mtx);
        std::pair<size_t, void*> branch=__popBranch();
        return branch;
    }

    virtual void* popBranch(){
        return _popBranch().second;
    }
    size_t serializeBranch(){
        //schedule_mtx.lock();
        //void* args;
        return 0;
    };
    void unserializeBranch(){
        
    };
    
    void expunge_and_report(){
        schedule_mtx.lock();
        std::map<size_t,size_t> branch_counter;
        //reporting about branch in fligh
        std::pair<size_t,void*> b;
        while((b=__popBranch()).second){
            if(branch_counter.find(b.first)==branch_counter.end()){
                branch_counter[b.first]=0;
            }
            branch_counter[b.first]+=1;
        }
        for(auto c:branch_counter){
            CVERBOSE<<"d("<<c.first<<"):"<<c.second<<std::endl;
        }
        schedule_mtx.unlock();

    }

};