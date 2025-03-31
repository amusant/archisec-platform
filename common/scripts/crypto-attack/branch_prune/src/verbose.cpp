#include "verbose.hh"
using namespace verbose;
bool verbose::verbose_switch;
std::ostream verbose::nullostream=std::ostream(nullptr);
std::ostream& verbose::_cout(){
    if(verbose_switch){
        return std::cout;
    }else{
        return nullostream;
    }
}

std::ostream& verbose::_cerr(){
    if(verbose_switch){
        return std::cerr;
    }else{
        return nullostream;
    }
}