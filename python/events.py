# Illustrative energy per event at reference voltage, in picojoules.
ENERGY={"fetch":5,"decode":8,"alu":3,"fpu":20,"simd":40,"reg_read":2,"reg_write":3,"l1":15,"l2":80,"dram":1000,"branch":4}
def event_energy(counts,voltage=1):
    if voltage<0 or any(n<0 for n in counts.values()):raise ValueError("events")
    return {k:ENERGY[k]*n*voltage**2*1e-12 for k,n in counts.items()}
def event_power(counts,seconds,voltage=1):
    if seconds<=0:raise ValueError("interval")
    return {k:v/seconds for k,v in event_energy(counts,voltage).items()}
