"""Exact triangular example and a finite exclusion on the recovered lattice.
Python standard library, arithmetic on integers. A prefix alone is only used to exclude.
"""
from itertools import combinations,product
from collections import Counter,defaultdict
import json,sys
from pathlib import Path

D=9
Z=(0,0)

def norm(p):
    a,b=p
    return a*a+a*b+b*b

def minus(p,q):
    return ((p[0]-q[0])%D,(p[1]-q[1])%D)

def action(p,k):
    a,b=p
    if k>=6:a,b=b,a
    for _ in range(k%6):
        a,b=-b,a+b
    return a%D,b%D

def orbit(p):
    return min(action(p,k) for k in range(12))

def shifted(T,p):
    return tuple(sorted(minus(q,p) for q in T))

def key(T):
    return min(shifted(W,p) for k in range(12)
               for W in [tuple(action(q,k) for q in T)] for p in W)

def primitive(T):
    return all(shifted(T,p)!=tuple(sorted(T)) for p in T if p!=Z)

def distances(T):
    return tuple(sorted(orbit(minus(p,q)) for p,q in combinations(T,2)))

def site(T):
    return sorted(sorted(orbit(minus(p,q)) for p in T if q!=p) for q in T)

def need(ok,why):
    if not ok:raise ValueError(why)

def validate(items):
    need(type(items) is list and len(items)==3,'triple of crystals required')
    kept=set()
    sig=None
    for obj in items:
        need(type(obj) is list and len(obj)==3,'offset count')
        need(all(type(a) is list and len(a)==2 and all(type(x) is int and 0<=x<D for x in a)
                 for a in obj),'residues')
        T=tuple(map(tuple,obj))
        need(Z in T and len(set(T))==3,'origin or collision')
        need(primitive(T),'extra period')
        need(key(T) not in kept,'equivalent motifs')
        kept.add(key(T))
        if sig is None:sig=site(T)
        need(sig==site(T),'different site orbits')
    return kept

def all_classes(cap):
    # Sum of the three translated theta measures through N=cap, before scaling.
    pts=tuple(product(range(D),repeat=2))
    limit=1
    while 3*limit**2<=4*cap:limit+=1
    shells={p:Counter() for p in pts}
    for a,b in product(range(1-limit,limit),repeat=2):
        m=norm((a,b))
        if m<=cap:shells[a%D,b%D][m]+=1
    buckets=defaultdict(set)
    for a,b in combinations(pts[1:],2):
        T=(Z,a,b)
        if not primitive(T):continue
        item=key(T)
        hist=shells[a]+shells[b]+shells[minus(a,b)]
        buckets[tuple(sorted(hist.items()))].add(item)
    return buckets

if __name__=='__main__':
    sets=validate(json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'witness.json').read_text()))
    print('witness orbits',sorted(sets))
    buckets=all_classes(81)
    print('classes',len(set.union(*buckets.values())),'size histogram',sorted(Counter(map(len,buckets.values())).items()))
    need(any(sets==items for items in buckets.values()),'example not isolated by prefix')
    need(max(map(len,buckets.values()))==3,'prefix too short')
    print('all candidate grids bounded by three; equal full site lists for the witness')

