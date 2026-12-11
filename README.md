# CPU Power, Thermal and Validation Framework

## Motivation
While studying CPU architecture, I became interested in what happens when a processor is no longer limited by instruction throughput, but by its power delivery and ability to dissipate heat. I wanted to understand how a processor changes operating points safely, and how a validation engineer can distinguish a correct protective response from a hardware or firmware defect.

## Problem statement
A CPU can execute instructions correctly at one operating point and fail during a voltage, clock or idle transition. Average power alone cannot explain thermal transients, leakage feedback or sequencing failures. This project builds an educational analytical model and a validation harness to expose those interactions. It is not calibrated commercial silicon.

## Architecture
```mermaid
flowchart TD
 W[Workload activity] --> P[Dynamic and leakage power]
 P --> T[Thermal RC model]
 T --> S[Temperature sensor]
 S --> C[Power management policy]
 C --> D[DVFS sequencer]
 D --> P
 D --> V[Validation assertions]
 S --> V
 V --> R[Reports]
```

## Quick start
Python 3.10+, CMake 3.16+, C++17 compiler. No third-party Python dependencies.
```sh
git clone https://github.com/Skanda-Mandya-Kumar/CPU_Power_Thermal_Model.git
cd CPU_Power_Thermal_Model
python3 python/simulate.py > model.csv
python3 python/visualize.py model.csv > model.svg
python3 -m unittest discover -s python -v
python3 python/validation.py
cmake -S . -B build
cmake --build build
ctest --test-dir build --output-on-failure
./build/simulator > cpp_model.csv
```
## Physics and units
Dynamic power = alpha * C * V^2 * f. Capacitance is in nF and frequency in GHz, so their product has SI scaling of one. Leakage = reference watts * voltage / 1 V * 2^((temperature - reference temperature)/doubling temperature). This is an assumed empirical law, not a transistor-level leakage model.
For constant power over a step, T_next = T_ambient + P*R + (T_previous - T_ambient - P*R)*exp(-dt/(R*C)). R is K/W, C is J/K, dt is seconds. Energy accumulates as watts times seconds. Leakage is evaluated at the start of each interval, so coupled power/thermal feedback is approximate.
## Operating points
| Frequency (GHz) | Voltage (V) |
|---|---|
| 1 | 0.70 |
| 2 | 0.85 |
| 3 | 1.00 |
| 4 | 1.15 |
These are fictional educational values, not recommendations for hardware.
```mermaid
stateDiagram-v2
 Idle --> VoltageSettle: raise voltage
 VoltageSettle --> Idle: settle then raise frequency
 Idle --> ClockSettle: lower frequency
 ClockSettle --> Idle: settle then lower voltage
```
The software model assumes instantaneous commanded changes and a configurable acknowledgment delay. The standalone RTL sequencer uses separate acknowledgments for both stages.
## Validation matrix
| Test | Expected result |
|---|---|
| Dynamic power | Quadratic voltage scaling, zero clocked activity when gated |
| RC step | Match analytical constant-power solution |
| DVFS | Safe voltage-frequency envelope throughout transition |
| Random transitions | Cover all 16 source-target pairs |
| Unsafe OPP injection | Checker flags low voltage at high frequency |
| Missing progress | Standalone watchdog detects timeout |
| Deep idle | Isolation, clock disable, retention and restoration |
| Thermal coupling | Neighbor warms under adjacent core load |
| Package allocation | Proportional requested allocation stays within budget |
| Thermal guard RTL | Threshold, hysteresis, invalid sensor fallback |
## Model scope
Integrated C++ and Python simulators model one core, synthetic activity, dynamic/leakage power, RC thermal response, DVFS and a heuristic thermal/power controller. Standalone components model event energy, multicore thermal coupling, idle retention, watchdogs and package budgets. They are not integrated into the main loop. Power budget and thermal thresholds are policy inputs, not hard guarantees; overshoot and minimum-OPP limitations are possible.
## Real hardware telemetry
On supported Linux systems, collect read-only sysfs data:
```sh
python3 scripts/telemetry.py 30 > telemetry.csv
```
Raw units and sensor paths are preserved. Energy counter wrap, sensor scope and asynchronous sampling require further processing. No voltage or frequency controls are written.
## Study guides
- [Interview preparation](docs/interview_preparation.md)
- [Silicon debugging methodology](docs/silicon_debugging.md)
## Limitations
No commercial silicon calibration, actual regulator/PLL timing, physical power delivery, full UPF power intent, calibrated per-block coefficients or verified hardware measurements. RTL modules are educational standalone components. CI and tests are configured but successful execution and synthesis have not yet been independently verified.
