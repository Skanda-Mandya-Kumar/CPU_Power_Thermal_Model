#pragma once
#include <cmath>
#include <algorithm>
struct Controller{double high=90,low=80,budget=65;bool throttled=false;
 int choose(double t,double p,double a,int i){if(!std::isfinite(t)||!std::isfinite(p)){throttled=true;return 0;}if(t>=high)throttled=true;else if(t<=low)throttled=false;if(throttled||p>budget)return std::max(0,i-1);if(a<.1)return 0;return std::min(3,i+1);}
};
