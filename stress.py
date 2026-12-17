"""Independent finite experiments with reciprocal intensities. Not a proof of reconstruction."""
from collections import defaultdict, Counter
from itertools import combinations, product
from fractions import Fraction as F
from math import gcd

assert __debug__
D=6
Z=(0,0)
# Twice cos(2*pi*j/6)
cs=[2,1,-1,-2,-1,1]
pts=list(product(range(D),repeat=2))[1:]

def characters(T):
    edges=[(a-c,b-d) for (a,b),(c,d) in combinations(T,2)]
    return tuple(len(T)+sum(cs[(x*u+y*v)%D] for u,v in edges)
                 for x,y in product(range(D),repeat=2))

def primitive(T):
    return not any({((a+x)%D,(b+y)%D) for a,b in T}==set(T) for x,y in T[1:])

def sector(p):
    return {characters((Z,)+z) for z in combinations(pts,p-1) if primitive((Z,)+z)}

def bands(a,b,c):
    # Through 64 c. Use Q >= (a x^2 + c y^2)/2.
    r=1
    while a*r*r<=128*c:r+=1
    bins=defaultdict(list)
    for x,y in product(range(1-r,r),range(12)):
        if y==0 and x<=0:continue
        k=a*x*x+b*x*y+c*y*y
        if k<=64*c:bins[k].append((x%D)*D+y%D)
    return [(k,tuple(v),F(4*k*k,4*a*c-b*b)) for k,v in sorted(bins.items())]

def spectrum(w,groups):
    ans=[]
    for n,js,k in groups:
        v=sum(w[j] for j in js)
        if v:ans.append((k,v))
    return tuple(ans)

def check(p):
    weights=sector(p)
    cases=Counter()
    keys={}
    total=0
    for a in range(1,6):
        for c in range(a,11):
            for b in range(a+1):
                if gcd(a,b,c)>1:continue
                forms=bands(a,b,c)
                for coeff in weights:
                    H=spectrum(coeff,forms)
                    M,w=H[0]
                    r=F(4*a*a,4*a*c-b*b)
                    s=F(4*c*c,4*a*c-b*b)
                    if M==r:
                        kind='tied minimum' if a==c else 'visible shortest'
                    else:
                        assert coeff[D]==0 and a<c
                        assert M==min(p**4*r,s)
                        if p**4*r==s:kind='line plus row'
                        elif p**4*r<s:kind='line first'
                        else:kind='row first'
                    cases[kind]+=1
                    total+=1
                    # Compare only a common number of observed peaks.
                    assert len(H)>=8
                    sig=tuple((x.numerator,x.denominator,y) for x,y in H[:8])
                    candidate=(a,b,c)
                    if sig in keys:assert keys[sig]==candidate,(keys[sig],candidate,sig[:3])
                    keys[sig]=candidate
    print(p,'sites;',total,'tests;',dict(sorted(cases.items())))
    assert len(cases)==5

if __name__=='__main__':
    for p in (2,3):check(p)

