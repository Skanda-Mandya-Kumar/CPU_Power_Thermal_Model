from dvfs import DVFS
from opp import safe,POINTS
import random
def check_sequence(seed=42,n=1000):
    r=random.Random(seed);d=DVFS();covered=set()
    for _ in range(n):
        old=d.index;target=r.randrange(len(POINTS));d.request(target)
        while d.phase!="idle":
            if not d.valid():raise AssertionError("unsafe transition")
            d.tick()
        if not d.valid():raise AssertionError("unsafe completion")
        covered.add((old,target))
    return covered
def check_fault(v,f):
    return not safe(v,f)
if __name__=="__main__":
    covered=check_sequence();assert len(covered)==16;assert check_fault(.7,4);print("OPP transition pairs covered:",len(covered))
