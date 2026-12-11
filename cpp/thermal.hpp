#pragma once
#include <cmath>
#include <stdexcept>
struct Thermal{double resistance=.8,capacitance=20,ambient=25,temperature=25;
 double step(double p,double dt){if(resistance<=0||capacitance<=0||p<0||dt<0)throw std::invalid_argument("thermal");double target=ambient+p*resistance;return temperature=target+(temperature-target)*std::exp(-dt/(resistance*capacitance));}
};
