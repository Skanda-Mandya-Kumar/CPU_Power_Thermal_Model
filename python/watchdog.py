class Watchdog:
    def __init__(self,timeout=5):
        if timeout<1:raise ValueError("timeout")
        self.timeout=timeout;self.age=0
    def tick(self,busy,progress=False):
        self.age=self.age+1 if busy and not progress else 0
        return self.age>=self.timeout
