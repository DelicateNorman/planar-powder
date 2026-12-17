from itertools import product
def group(s,x,y):
    if s=='oblique':yield x,y
    if s=='rhombus':yield x,y;yield y,x
    if s=='centered':yield x,y;yield -x-y,y
    if s in ('rect','square'):
        yield x,y;yield x,-y
    if s=='square':
        yield y,x;yield y,-x
    if s=='tri':
        for _ in range(3):
            yield x,y;yield y,x
            x,y=-y,x+y

def screen(s,d):
    pts=list(product(range(d), repeat=2))[1:]
    def neg(x,y):return -x%d,-y%d
    def sub(u,v):return neg(u[0]+v[0],u[1]+v[1])
    ops={p:[(i*t%d,j*t%d) for i,j in group(s,*p) for t in [-1,1]] for p in pts}
    o={p:min(w) for p,w in ops.items()}
    def rep(tri):return min(tuple(sorted(w)) for w in zip(*(ops[p] for p in tri)))
    res={}
    for u in sorted(set(o.values())):
        for v in pts:
            w=sub(u,v)
            if w==(0,0) or u==v==w or not u<=o[v]<=o[w]:continue
            z=rep((u,v,w))
            res.setdefault((u,o[v],o[w]),set()).add(z)
    return res
if __name__=='__main__':
    for s in ('oblique','rect','rhombus','square','tri'):
        for d in range(2,16):
            a=screen(s,d)
            g=max(map(len,a.values()),default=0)
            if g>=2:
                print(s,d,g,next((i,j) for i,j in a.items() if len(j)==g))
                break
        else:print(s,'none')
