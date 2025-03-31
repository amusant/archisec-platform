


#include <iostream>

#include <stdio.h>
#include <unistd.h>
#include <stdlib.h>
#include <stdbool.h>
#include <execinfo.h>
#include <signal.h>

#include <sched.h>
#include <sys/resource.h>
#include <sys/time.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/types.h>
#include <sys/stat.h>
#include <assert.h>
#include <pthread.h>
#include <stdint.h>
#include <string.h>
#include <string>
#include <map>
#include <exception>
#include <chrono>
#include "verbose.hh"
#include "solver_run.hh"

template<class DurationIn, class FirstDuration, class...RestDurations>
std::string formatDuration(DurationIn d)
{   
    auto val = std::chrono::duration_cast<FirstDuration>(d);

    std::string out = std::to_string(val.count());

    if constexpr(sizeof...(RestDurations) > 0) {
        out += "::" + formatDuration<DurationIn, RestDurations...>(d - val);
    }

    return out;
}

template<class DurationIn>
std::string formatDuration(DurationIn) { return {}; } 



using bignum_t=mpz_class;
void test(size_t nbit,size_t window,int cplx){
   //RSA_gen_mpz gen(nbit);
   //gen.print_info();
   //std::vector<char> corrupt_dbits=gen.sliding_window_dbits(window,cplx);
   //std::cout<<"corrupt dbits:";
   //gen.print_bits(corrupt_dbits);
   //std::cout<<std::endl;
   //std::chrono::steady_clock::time_point begin = std::chrono::steady_clock::now();
   //RSA_branch_prune_nocrt(gen.e,gen.n,corrupt_dbits,30);
   //std::chrono::steady_clock::time_point end = std::chrono::steady_clock::now();
   //auto dur=std::chrono::duration_cast<std::chrono::microseconds>(end-begin);
   //std::cout<<"p:"<<gen.p<<std::endl;
   //std::cout<<"q:"<<gen.q<<std::endl;
   //std::cout<<"elapsed time:"
   //<<formatDuration<
   //std::chrono::microseconds,
   //std::chrono::hours,std::chrono::minutes,
   //std::chrono::seconds,std::chrono::milliseconds>
   //(dur)<<std::endl;

}
using handler_t=void(int);
void traceback_handler(int sig) {
  void *array[10];
  size_t size;

  // get void*'s for all entries on the stack
  size = backtrace(array, 10);

  // print out all the frames to stderr
  fprintf(stderr, "Error: signal %d:\n", sig);
  backtrace_symbols_fd(array, size, STDERR_FILENO);
  exit(1);
}
void exit_handler(int sig){
    std::exit(0);
}
//{SIGSEGV,traceback_handler},
std::map<int,handler_t*> signal_map={
    {SIGSEGV,traceback_handler},
    {SIGILL,traceback_handler},
    {SIGINT,exit_handler},
    { SIGQUIT,exit_handler},
    { SIGTSTP,exit_handler},
    {SIGFPE,traceback_handler}
};


void register_signals(){
    for(auto item: signal_map){
        int sig=item.first;
        handler_t* handler=item.second;
        if(signal(sig, handler) == SIG_ERR){
            printf("signal error:%i\n",sig);
            exit(1);
        }
    }
    std::set_terminate([](){traceback_handler(0);});
}

RSA_gen_mpz init_from_parser(argparse::ArgumentParser& argparser){
    if(argparser.present("--nbit")){
        size_t nbit=argparser.get<int>("--nbit");
        return RSA_gen_mpz(nbit);
    }else if(argparser.present("--pub")){
        std::string pub=argparser.get<std::string>("--pub");
        return RSA_gen_mpz(pub,false);
    }else if(argparser.present("--priv")){
        std::string pub=argparser.get<std::string>("--priv");
        return RSA_gen_mpz(pub,true);
    }
    
    return RSA_gen_mpz(1024);
}

int run_solver(argparse::ArgumentParser& argparser){
    //generate RSA keys
    
    RSA_gen_mpz gen=init_from_parser (argparser);
    
    gen.print_info(CVERBOSE);


    std::string id=argparser.get<std::string>("solver-mode");
    int tc=argparser.get<int>("--thread");

    RSA_solver_run* solv_run=RSA_solver_run::create_run(id,&gen);
    solv_run->prepare(argparser,tc);

    //launching run
    std::chrono::steady_clock::time_point begin = std::chrono::steady_clock::now();
    solv_run->run();
    std::chrono::steady_clock::time_point end = std::chrono::steady_clock::now();
    auto dur=std::chrono::duration_cast<std::chrono::microseconds>(end-begin);

    //result
    solv_run->print_result();

    std::cout<<"elapsed time:"<<
    formatDuration<
    std::chrono::microseconds,
    std::chrono::hours,std::chrono::minutes,
    std::chrono::seconds,std::chrono::milliseconds>
    (dur)<<std::endl;
    return 0;

}
void gmp_conf_print(void){
    CVERBOSE<<"GMP:"<< __GNU_MP_VERSION<<"."<<__GNU_MP_VERSION_MINOR<<std::endl;
    CVERBOSE<<__GMP_CC<<std::endl;
    CVERBOSE<<__GMP_CFLAGS<<std::endl;
}

int main(int argc,char** argv){
    register_signals();
    gmp_conf_print();
    argparse::ArgumentParser program("attack", "1.0", argparse::default_arguments::help);

    program.add_argument("solver-mode")
    .help("Specify solver mode")
    .default_value("");

    program.add_argument("--cplx")
    .help("Specify cplx")
    .scan<'f', float>().default_value(0.0f);
    program.add_argument("--window")
    .help("Specify window")
    .scan<'i', int>();

    program.add_argument("--nbit")
    .help("Specify RSA nbit")
    .scan<'i', int>();


    
    program.add_argument("--dp-SM")
    .help("Specify DP SM series");

    program.add_argument("--dq-SM")
    .help("Specify DQ SM series");
    
    program.add_argument("--pub")
    .help("Specify RSA pub key");

    program.add_argument("--priv")
    .help("Specify RSA private key");

    program.add_argument("--thread")
    .help("Specify thread count")
    .scan<'i', int>();

    program.add_argument("--k-hint")
    .help("Specify a hint for k");
    
    program.add_argument("--verbose").store_into(verbose::verbose_switch);

    program.add_argument("--priv-out")
    .help("Specify output for a private key");

    

    try {
        program.parse_args(argc, argv);
    }catch (const std::exception& err) {
      std::cerr << err.what() << std::endl;
      std::cerr << program;
      std::terminate();
    }

    run_solver(program);
    return 0;
}
