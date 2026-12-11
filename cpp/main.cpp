#include "power.hpp"
#include "thermal.hpp"
#include "dvfs.hpp"
#include "controller.hpp"
#include <iostream>
double activity(double t){return t<5?.05:t<35?.95:t<45?.4:t<75?1.:.02;}
int main(){PowerModel p;Thermal th;DVFS d;Controller c;double energy=0,dt=.1;std::cout<<"time_s,activity,voltage_v,frequency_ghz,dynamic_w,leakage_w,total_w,temp_c,energy_j\n";for(int i=0;i<1000;i++){double a=activity(i*dt);d.tick();auto [dyn,leak]=p.evaluate(d.v,d.f,a,th.temperature);double temp=th.step(dyn+leak,dt);energy+=(dyn+leak)*dt;if(!safe(d.v,d.f))return 1;std::cout<<(i+1)*dt<<","<<a<<","<<d.v<<","<<d.f<<","<<dyn<<","<<leak<<","<<dyn+leak<<","<<temp<<","<<energy<<"\n";d.request(c.choose(temp,dyn+leak,a,d.index));}}
