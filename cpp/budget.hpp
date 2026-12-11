#pragma once
#include <vector>
#include <deque>
#include <numeric>
#include <algorithm>
#include <stdexcept>
struct PowerWindow{std::deque<double> q;unsigned cap;explicit PowerWindow(unsigned n=10):cap(n){if(!n)throw std::invalid_argument("window");}double update(double p){if(p<0)throw std::invalid_argument("power");q.push_back(p);if(q.size()>cap)q.pop_front();return std::accumulate(q.begin(),q.end(),0.)/q.size();}};
inline std::vector<double> allocate_budget(std::vector<double> p,double budget){if(budget<0)throw std::invalid_argument("budget");for(auto x:p)if(x<0)throw std::invalid_argument("demand");double sum=std::accumulate(p.begin(),p.end(),0.);double s=sum?std::min(1.,budget/sum):1.;for(auto &x:p)x*=s;return p;}
