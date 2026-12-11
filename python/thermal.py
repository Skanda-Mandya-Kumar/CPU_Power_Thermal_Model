import math
from dataclasses import dataclass
@dataclass
class Thermal:
    resistance:float=.8
    capacitance:float=20
    ambient:float=25
    temperature:float=25
    def __post_init__(self):
        if min(self.resistance,self.capacitance)<=0:raise ValueError("thermal parameters")
    def step(self,power,dt):
        if power<0 or dt<0:raise ValueError("power or time")
        target=self.ambient+power*self.resistance
        self.temperature=target+(self.temperature-target)*math.exp(-dt/(self.resistance*self.capacitance))
        return self.temperature
