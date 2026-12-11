#include "power.hpp"
#include "thermal.hpp"
#include "dvfs.hpp"
#include "controller.hpp"
#include <stdexcept>
void check(bool b){if(!b)throw std::runtime_error("check failed");}
int main(){PowerModel p;check(p.evaluate(1,3,.5,40).first==30);check(p.evaluate(1,3,.5,40,false).first==0);Thermal t;check(std::abs(t.step(50,16)-(65-40/std::exp(1.)))<1e-9);DVFS d;d.request(3);check(d.f==1&&d.v==1.15);d.tick();d.tick();check(d.f==4&&safe(d.v,d.f));d.request(0);check(d.f==1&&d.v==1.15);d.tick();d.tick();check(d.v==.7);Controller c;check(c.choose(91,10,1,3)==2);check(c.choose(85,10,1,2)==1);}
