import csv,sys
from power import PowerModel
from thermal import Thermal
from dvfs import DVFS
from controller import Controller
from workloads import activity_at
def simulate(seconds=100,dt=.1):
    if seconds<=0 or dt<=0:raise ValueError("duration")
    p=PowerModel();th=Thermal();d=DVFS();c=Controller();energy=0
    for i in range(round(seconds/dt)):
        t=i*dt;a=activity_at(t);d.tick()
        dyn,leak=p.evaluate(d.v,d.f,a,th.temperature)
        temp=th.step(dyn+leak,dt);energy+=(dyn+leak)*dt
        yield dict(time_s=(i+1)*dt,activity=a,voltage_v=d.v,frequency_ghz=d.f,dynamic_w=dyn,leakage_w=leak,total_w=dyn+leak,temp_c=temp,energy_j=energy,phase=d.phase,throttled=int(c.throttled))
        if not d.valid():raise RuntimeError("unsafe OPP")
        d.request(c.choose(temp,dyn+leak,a,d.index))
if __name__=="__main__":
    rows=iter(simulate());first=next(rows);w=csv.DictWriter(sys.stdout,fieldnames=list(first));w.writeheader();w.writerow(first);w.writerows(rows)
