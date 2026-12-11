import math
class Controller:
    def __init__(self,high=90,low=80,budget=65):
        if low>=high or budget<=0:raise ValueError("thresholds")
        self.high=high;self.low=low;self.budget=budget;self.throttled=False
    def choose(self,temp,power,activity,index,max_index=3):
        if not math.isfinite(temp) or not math.isfinite(power):self.throttled=True;return 0
        if temp>=self.high:self.throttled=True
        elif temp<=self.low:self.throttled=False
        if self.throttled or power>self.budget:return max(0,index-1)
        if activity<.1:return 0
        return min(max_index,index+1)
