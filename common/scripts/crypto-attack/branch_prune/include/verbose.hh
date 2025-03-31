#pragma once
#include <iostream>
#include "argparse.hpp"

namespace verbose{
extern std::ostream nullostream;
extern bool verbose_switch;
std::ostream& _cout();
std::ostream&  _cerr();
inline std::ostream& cout(){return _cout();}
inline std::ostream& cerr(){return _cerr();}
}

#define CVERBOSE verbose::_cout()
