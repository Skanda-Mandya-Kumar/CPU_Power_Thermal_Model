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
