from dataclasses import dataclass
@dataclass(frozen=True)
class OPP:
    ghz:float
    volts:float
POINTS=(OPP(1,.7),OPP(2,.85),OPP(3,1),OPP(4,1.15))
def safe(v,f,points=POINTS):
    return any(f<=p.ghz and v>=p.volts for p in points) and f>=0
