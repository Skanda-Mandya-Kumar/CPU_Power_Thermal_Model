#pragma once
#include <cmath>
#include <stdexcept>
#include <utility>
struct PowerModel{double capacitance_nf=20,leakage_ref=5,reference=40,doubling=30;
 std::pair<double,double> evaluate(double v,double f,double a,double t,bool clock=true,bool powered=true)const{if(!std::isfinite(v)||!std::isfinite(f)||!std::isfinite(a)||!std::isfinite(t)||v<0||f<0||a<0||a>1||doubling<=0)throw std::invalid_argument("power");if(!powered)return {0,0};return {clock?capacitance_nf*a*v*v*f:0,leakage_ref*v*std::pow(2.,(t-reference)/doubling)};}
};
