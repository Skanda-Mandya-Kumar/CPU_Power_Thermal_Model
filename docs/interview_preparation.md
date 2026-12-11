# CPU validation interview preparation
## Power fundamentals
Dynamic power = alpha C V^2 f. Leakage persists with clocks stopped and increases with temperature in this model. Energy is integral of power over time. TDP is a platform-specific thermal design metric, not instantaneous power.
## DVFS
Raise voltage and wait for regulator acknowledgment before raising frequency; lower frequency before reducing voltage. Validate all legal operating-point pairs, busy requests, timeouts and stale acknowledgments. Actual sequencing is platform-specific.
## Idle
Clock gating preserves powered state; power gating requires isolation and possibly retention. Check interrupt wakeup, register signatures, residency and latency.
## Thermal
Thermal resistance sets steady-state rise; capacitance sets transient response. Test threshold crossing, hysteresis, sensor invalidity, cooling and recovery. A controller threshold is not a guarantee of zero overshoot.
## Debug scenario
A core fails only at high frequency: reproduce with a fixed workload, record approved OPP, temperature, frequency and error logs, isolate core and workload, compare against a known-good baseline. Never bypass platform protection or exceed approved operating limits.
## Explain the project
The simulator uses assumed coefficients and synthetic activity. The checker tests modeled invariants, not actual silicon. Linux telemetry is a separate read-only collection path.
