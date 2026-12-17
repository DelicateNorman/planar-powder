"""Counterexamples to shortcuts. Exact small phase tests and negative witnesses."""
from itertools import combinations,product
from copy import deepcopy
import json
from pathlib import Path
from certificate import validate
from stress import characters,primitive,bands,spectrum,Z,pts
assert __debug__
d=json.loads(Path('witness.json').read_text())
def reject(x,reason):
    try:
        validate(x)
    except ValueError as e:
        assert str(e)==reason
        return
    raise AssertionError(reason)

reject(d[:2],'triple of crystals required')
reject([d[0],d[1],d[0]],'equivalent motifs')
for value,why in [
    ([[0,0],[3,6],[6,3]],'extra period'),
    ([[0,0],[1,2],[1,2]],'origin or collision'),
    ([[0,0],[1,2],[1,3]],'different site orbits'),
    ([[0,0],[1,2],[7,6]],'equivalent motifs'),
    ([[0,0],[1,2],[6,8]],'equivalent motifs'),
    ([[0,0],[1,2],[6,9]],'residues'),
    ([[0,0],[1,2],[False,1]],'residues'),
    ([[0,0],[1,2]],'offset count')]:
    reject(d[:2]+[value],why)
print('10 malformed or false examples rejected')

# The two quadratic forms in the last line/row overlap have the same determinant.
p=characters((Z,(3,2)))
a,b=(spectrum(p,bands(*form)) for form in [(1,1,10),(3,3,4)])
assert a[:3]==b[:3] and a[3]!=b[3]
print('line/row false match through three peaks, separates at',a[3],b[3])

def w(c,i,j):
    return c[(i%6)*6+(j%6)]
double=tri=0
for pair in combinations(pts,2):
    T=(Z,)+pair
    if not primitive(T):continue
    q=characters(T)
    if w(q,1,1)==w(q,1,-1)==0:
        double+=1
        assert w(q,1,0)+w(q,0,1)==5
    if w(q,1,1)==w(q,2,-1)==w(q,-1,2)==0:
        tri+=1
        assert w(q,1,0)+w(q,0,1)+w(q,1,-1)==9
assert double and tri
print('both diagonals dark',double,'whole triangular second shell dark',tri)

