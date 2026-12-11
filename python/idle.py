class IdleDomain:
    def __init__(self,wake_steps=3):
        if wake_steps<1:raise ValueError("wake")
        self.state="active";self.isolated=False;self.powered=True;self.clock=True;self.saved=None;self.register=0;self.wake_steps=wake_steps;self.remaining=0
    def enter(self,deep=False):
        if self.state!="active":return False
        self.clock=False
        if deep:self.saved=self.register;self.isolated=True;self.powered=False;self.register=None
        self.state="deep" if deep else "shallow";return True
    def wake(self):
        if self.state not in ("deep","shallow"):return False
        self.powered=True;self.remaining=self.wake_steps;self.state="waking";return True
    def tick(self):
        if self.state!="waking":return
        self.remaining-=1
        if self.remaining==0:
            if self.isolated:self.register=self.saved
            self.isolated=False;self.clock=True;self.state="active"
    def valid(self):return (self.powered or self.isolated) and (not self.clock or self.powered and not self.isolated)
