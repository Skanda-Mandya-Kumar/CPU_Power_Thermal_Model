#pragma once
#include <map>
#include <string>
#include <cstdint>
#include <stdexcept>
inline std::map<std::string,double> event_energy(const std::map<std::string,std::uint64_t>&counts,double v=1){if(v<0)throw std::invalid_argument("voltage");const std::map<std::string,double> e{{"fetch",5},{"decode",8},{"alu",3},{"fpu",20},{"simd",40},{"reg_read",2},{"reg_write",3},{"l1",15},{"l2",80},{"dram",1000},{"branch",4}};std::map<std::string,double> out;for(auto &p:counts)out[p.first]=e.at(p.first)*p.second*v*v*1e-12;return out;}
