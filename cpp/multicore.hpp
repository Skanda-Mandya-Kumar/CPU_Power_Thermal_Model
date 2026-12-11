#pragma once
#include <vector>
#include <stdexcept>
struct ThermalNetwork{std::vector<double> t;double ambient=25,r=.8,c=20,g=.1;explicit ThermalNetwork(unsigned n=4):t(n,25){if(!n)throw std::invalid_argument("cores");}
 std::vector<double> step(const std::vector<double>&p,double dt){if(p.size()!=t.size()||dt<0||r<=0||c<=0||g<0||dt*(1/r+2*g)>c)throw std::invalid_argument("thermal");auto old=t;for(unsigned i=0;i<t.size();++i){if(p[i]<0)throw std::invalid_argument("power");double flow=0;if(i)flow+=old[i-1]-old[i];if(i+1<t.size())flow+=old[i+1]-old[i];t[i]=old[i]+dt/c*(p[i]-(old[i]-ambient)/r+g*flow);}return t;}
};
