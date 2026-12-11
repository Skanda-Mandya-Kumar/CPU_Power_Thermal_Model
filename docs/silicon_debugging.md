# Silicon debugging methodology
1. Define expected behavior and platform-approved operating limits.
2. Record firmware, kernel, workload, ambient and cooling configuration.
3. Establish idle baseline; run bounded supported stress workload with protections enabled.
4. Correlate monotonic timestamps across frequency, energy, temperature and error logs.
5. Distinguish requested frequency from observed frequency and thermal zones from core junction sensors.
6. Energy counters may wrap; use the reported maximum range and reject ambiguous intervals. Power is delta joules / delta seconds.
7. Isolate one variable at a time; repeat and report distributions.
8. Stop on platform warnings, unexpected temperature or instability. Do not disable protection.
9. Compare model residuals only after calibrating coefficients and identifying sensor scope.
## Example read-only tools
perf stat, turbostat, lm-sensors, powercap sysfs, cpufreq sysfs, dmesg. Availability and permissions vary.
