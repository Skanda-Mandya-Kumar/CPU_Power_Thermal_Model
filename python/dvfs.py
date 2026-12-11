from opp import POINTS,safe
class DVFS:
    def __init__(self,index=0,settle_steps=2):
        if not 0<=index<len(POINTS) or settle_steps<1:raise ValueError("configuration")
        self.index=index;self.target=index;self.v=POINTS[index].volts;self.f=POINTS[index].ghz;self.phase="idle";self.remaining=0;self.settle=settle_steps
    def request(self,index):
        if not 0<=index<len(POINTS):raise ValueError("OPP")
        if self.phase!="idle":return False
        self.target=index
        if index==self.index:return True
        p=POINTS[index]
        if index>self.index:self.v=p.volts;self.phase="voltage_settle"
        else:self.f=p.ghz;self.phase="clock_settle"
        self.remaining=self.settle;return True
    def tick(self,ack=True):
        if self.phase=="idle":return
        if not ack:return
        self.remaining-=1
        if self.remaining:return
        p=POINTS[self.target]
        if self.phase=="voltage_settle":self.f=p.ghz
        else:self.v=p.volts
        self.index=self.target;self.phase="idle"
    def valid(self):return safe(self.v,self.f)
