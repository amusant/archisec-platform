#include "solver_run.hh"


std::map<std::string,RSA_solver_run::create_fn_ptr>* RSA_solver_run::solver_run_map=nullptr;

 bool RSA_solver_run::_add_map(std::string id,create_fn_ptr _create_fn_ptr) {
        if(!RSA_solver_run::solver_run_map)
                RSA_solver_run::solver_run_map=new std::map<std::string,RSA_solver_run::create_fn_ptr>();
        (*solver_run_map)[id]=_create_fn_ptr;
        return true;
 };
RSA_solver_run* RSA_solver_run::create_run(std::string id,RSA_gen_mpz* _rsa_gen){
        if(solver_run_map->find(id)==solver_run_map->end()){
                exit(1);
        }
        return (*solver_run_map)[id](_rsa_gen);
}