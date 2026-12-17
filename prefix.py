"""Explore powder-degenerate triples beyond edge-orbit equivalence."""
from screen import screen
from collections import defaultdict
from functools import lru_cache
from math import isqrt

def family(A,B,C):
    if A==C and B==A:return 'tri'
    if A==C and B==0:return 'square'
    if B==0:return 'rect'
    if A==C:return 'rhombus'
    if B==A:return 'centered'
    return 'oblique'

def search(A,B,C,d,cap=10):
    g=family(A,B,C)
    triples=lookup(g,d)
    @lru_cache(None)
    def edge(p):
        h=isqrt(2*cap)+2
        counts=defaultdict(int)
        for i in range(-h,h+1):
            x=d*i+p[0]
            for j in range(-h,h+1):
                y=d*j+p[1]
                k=A*x*x+B*x*y+C*y*y
                if k<=A*d*d*cap:counts[k]+=1
        return counts
    buckets=defaultdict(list)
    for key,reps in triples.items():
        c=defaultdict(int)
        for p in key:
            for j,k in edge(p).items():c[j]+=k
        h=tuple(sorted(c.items()))
        buckets[h].append(key)
    sizes=[(sum(len(triples[k]) for k in obs),len(obs),obs) for obs in buckets.values()]
    return max(sizes,default=(0,0,[]))

lookup=lru_cache(None)(screen)
if __name__=="__main__":
    from math import gcd
    for d in range(3,15):
        best=(0,0)
        for A in range(1,7):
            for C in range(A,10):
                for B in range(A+1):
                    if gcd(A,B,C)>1:continue
                    trial=search(A,B,C,d,6)
                    if not trial or trial[:2]<=best:continue
                    best=trial[:2]
                    print(d,(A,B,C),best,trial[2][:4],flush=True)
