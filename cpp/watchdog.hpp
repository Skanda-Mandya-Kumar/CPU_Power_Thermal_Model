#pragma once
#include <stdexcept>
struct Watchdog{unsigned age=0,timeout;explicit Watchdog(unsigned t=5):timeout(t){if(!t)throw std::invalid_argument("timeout");}bool tick(bool busy,bool progress=false){age=busy&&!progress?age+1:0;return age>=timeout;}};
