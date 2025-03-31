#include "rsa/rsa_gen.hh"
#include "argparse.hpp"
#include <map>
#include <string>
#include <type_traits>
#include <stdexcept>

class RSA_solver_run{
    protected:
    RSA_gen_mpz* rsa_gen;
    public:
    RSA_solver_run(RSA_gen_mpz* _rsa_gen){
        rsa_gen=_rsa_gen;
    }
    virtual bool prepare(argparse::ArgumentParser& aparser,size_t thread_count)=0;
    virtual bool run(void)=0;
    virtual void print_result(void)=0;

    static RSA_solver_run* create([[maybe_unused]] RSA_gen_mpz* _rsa_gen ){
        throw std::runtime_error("using incomplete solver run fuction");
        return (RSA_solver_run*)nullptr;
    };
    typedef RSA_solver_run* (*create_fn_ptr)(RSA_gen_mpz* );
    private:
    static std::map<std::string,create_fn_ptr>* solver_run_map;
    private:
    static bool _add_map(std::string id,create_fn_ptr _create_fn_ptr);
    public:
    template <class Solver_run_child_t>
    static std::enable_if_t<std::is_base_of<RSA_solver_run,Solver_run_child_t>::value,bool> REGISTER_RUN(std::string id){
        return _add_map(id,Solver_run_child_t::create);
    };
    static RSA_solver_run* create_run(std::string id,RSA_gen_mpz* _rsa_gen);
};