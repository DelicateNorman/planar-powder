"""Optional finite scan: not a proof of the global maximum."""
from prefix import search,lookup
for d in [6,7,8,9,10,11,12,14,15,16,18,20,21,24,28,30]:
 best=(0,0)
 for f in [(1,0,1),(1,1,1),(1,0,2),(1,0,3),(1,0,4),(1,0,7),(1,1,2),(1,1,3),(1,1,4),(2,1,2),(2,1,3),(2,1,5),(2,2,3),(2,2,7),(3,1,3),(3,2,3),(3,3,4),(3,3,7),(4,3,4),(5,3,9)]:
    trial=search(*f,d,6)
    if trial[:2]<=best:continue
    best=trial[:2]
    print(d,f,best,trial[2][:4])
 print('end',d)
 lookup.cache_clear()
