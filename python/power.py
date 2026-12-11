import math
from dataclasses import dataclass
@dataclass(frozen=True)
class PowerModel:
    capacitance_nf:float=20
    leakage_ref_w:float=5
    reference_c:float=40
    doubling_c:float=30
    def __post_init__(self):
        if not all(math.isfinite(x) for x in (self.capacitance_nf,self.leakage_ref_w,self.reference_c,self.doubling_c)) or min(self.capacitance_nf,self.leakage_ref_w)<0 or self.doubling_c<=0:raise ValueError("power parameters")
    def evaluate(self,v,f,activity,temp,clock_on=True,power_on=True):
        if not all(math.isfinite(x) for x in (v,f,activity,temp)) or min(v,f)<0 or not 0<=activity<=1:raise ValueError("operating point")
        if not power_on:return 0.,0.
        return (self.capacitance_nf*activity*v*v*f if clock_on else 0.,self.leakage_ref_w*v*2**((temp-self.reference_c)/self.doubling_c))
