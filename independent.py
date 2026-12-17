"""A second enumeration, from lattice isometries and cycles. No floats."""
from itertools import product, combinations
from collections import Counter,defaultdict
from pathlib import Path
import json
from screen import screen
from certificate import all_classes, key, validate

assert __debug__
def N(x,y):return (2*x+y)**2+3*y*y

# Form every basis of the same Gram matrix using the unit vectors.
U=[p for p in product(range(-1,2),repeat=2) if N(*p)==4]
G=[(a,b,c,d) for (a,c),(b,d) in product(U,repeat=2) if N(a-b,c-d)==4]
assert len(G)==12

def orbit(p):
    x,y=p
    return [(x*a+y*b,x*c+y*d) for a,b,c,d in G]

def least(T):
    return min(tuple(sorted(((i-u)%9,(j-v)%9) for i,j in triple))
               for triple in zip(*(orbit(p) for p in T)) for u,v in triple)

cycles=screen('tri',9)
grid={}
for group,triangles in cycles.items():
    for a,b,c in triangles:
        tri=((0,0),a,(-c[0]%9,-c[1]%9))
        assert ((a[0]+b[0]+c[0])%9,(a[1]+b[1]+c[1])%9)==(0,0)
        z=least(tri)
        assert z==key(tri) and z not in grid
        grid[z]=group

def translated(p):
    u,v=p
    return tuple(sorted(q for i,j in product(range(-3,4),repeat=2)
                        if (q:=N(u+9*i,v+9*j))<=324))

def sig(T):
    A,B,C=T
    return tuple(sorted(translated((a[0]-b[0],a[1]-b[1])) for a,b in combinations(T,2)))

direct={k:sig(k) for k in grid}
assert len(grid)==117

def partition(d):
    p=defaultdict(set)
    for k,x in d.items():p[x].add(k)
    return {frozenset(s) for s in p.values()}

buckets=all_classes(81)
assert partition(grid)==partition(direct)=={frozenset(s) for s in buckets.values()}
print('matched 117 classes in 106 groups by full partition comparison')

# Independently count every grid motif modulo translations, without fixing an origin.
raw=Counter()
for tri in combinations(product(range(9),repeat=2),3):
    i,j,k=tri
    if all((a-b)%9==(b-c)%9==(c-a)%9 for a,b,c in zip(i,j,k)):
        continue
    raw[least(tri)]+=1
assert set(raw)==set(grid) and sum(raw.values())==85212
print('primitive unordered grid triples',sum(raw.values()),'basis isometries',len(G))
examples=json.loads(Path('witness.json').read_text())
validate(examples)
# Try all 78 changes of the last point in the third witness.
count=0
for a in product(range(9),repeat=2):
    if list(a) in examples[2]: continue
    try:
        validate(examples[:2]+[examples[2][:2]+[list(a)]])
    except ValueError:count+=1
    else:
        assert a==(6,5)
print('single-site variants rejected',count,'allowed third-vertex swap (6,5)')

