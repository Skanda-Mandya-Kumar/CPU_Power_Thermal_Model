#pragma once
#include <array>
#include <stdexcept>
struct OPP{double f,v;};
inline constexpr std::array<OPP,4> points{{{1,.7},{2,.85},{3,1},{4,1.15}}};
inline bool safe(double v,double f){for(auto p:points)if(f>=0&&f<=p.f&&v>=p.v)return true;return false;}
struct DVFS{int index=0,target=0,remaining=0,settle=2;double v=.7,f=1;enum Phase{Idle,Voltage,Clock} phase=Idle;
 bool request(int i){if(i<0||i>=int(points.size()))throw std::invalid_argument("OPP");if(phase!=Idle)return false;target=i;if(i==index)return true;if(i>index){v=points[i].v;phase=Voltage;}else{f=points[i].f;phase=Clock;}remaining=settle;return true;}
 void tick(bool ack=true){if(phase==Idle||!ack)return;if(--remaining)return;if(phase==Voltage)f=points[target].f;else v=points[target].v;index=target;phase=Idle;}
};
