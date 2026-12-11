class ThermalNetwork:
    def __init__(self,n=4,ambient=25,resistance=.8,capacitance=20,coupling=.1):
        if n<1 or min(resistance,capacitance)<=0 or coupling<0:raise ValueError("network")
        self.t=[ambient]*n;self.ambient=ambient;self.r=resistance;self.c=capacitance;self.g=coupling
    def step(self,powers,dt):
        if len(powers)!=len(self.t) or min(powers)<0 or dt<0 or dt*(1/self.r+2*self.g)>self.c:raise ValueError("unstable step or input")
        old=self.t[:]
        self.t=[t+dt/self.c*(powers[i]-(t-self.ambient)/self.r+self.g*sum(old[j]-t for j in (i-1,i+1) if 0<=j<len(old))) for i,t in enumerate(old)]
        return self.t[:]
