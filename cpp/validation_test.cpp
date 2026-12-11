#include "dvfs.hpp"
#include "watchdog.hpp"
#include "idle.hpp"
#include "multicore.hpp"
#include "budget.hpp"
#include "events.hpp"
#include <random>
#include <set>
#include <cmath>
void check(bool b){if(!b)throw std::runtime_error("validation");}
int main(){DVFS d;std::mt19937 rng(42);std::set<std::pair<int,int>> pairs;for(int i=0;i<1000;i++){int old=d.index,target=rng()%4;d.request(target);while(d.phase!=DVFS::Idle){check(safe(d.v,d.f));d.tick();}check(safe(d.v,d.f));pairs.emplace(old,target);}check(pairs.size()==16);check(!safe(.7,4));Watchdog w(2);check(!w.tick(true));check(w.tick(true));IdleDomain id;id.reg=42;id.enter(true);check(id.valid());id.wake();for(int i=0;i<3;i++){id.tick();check(id.valid());}check(id.reg==42);ThermalNetwork n(2);n.step({50,0},1);check(n.step({50,0},1)[1]>25);check(allocate_budget({40,60},50)[0]==20);check(std::abs(event_energy({{"alu",100}}).at("alu")-300e-12)<1e-20);}
