from collections import deque
class PowerWindow:
    def __init__(self,samples=10):
        if samples<1:raise ValueError("samples")
        self.q=deque(maxlen=samples)
    def update(self,power):
        if power<0:raise ValueError("power")
        self.q.append(power);return sum(self.q)/len(self.q)
def allocate_budget(demands,budget):
    if budget<0 or any(x<0 for x in demands):raise ValueError("budget")
    total=sum(demands);scale=min(1,budget/total) if total else 1
    return [x*scale for x in demands]
