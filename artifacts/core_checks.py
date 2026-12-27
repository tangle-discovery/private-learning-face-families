"""Finite supplements for the core lemma, not an all-parameter proof."""
from fractions import Fraction
from itertools import product
import json

def case(m,p):
    points=list(product(range(p),repeat=m));size=len(points)
    panels=[]
    for j in range(m):
        buckets={}
        for index,point in enumerate(points):
            key=point[:j]+point[j+1:]
            buckets.setdefault(key,0);buckets[key]|=1<<index
        panels.extend(buckets.values())
    def stats(mask):
        count=mask.bit_count()
        P=sum(bool(mask&U) for U in panels)
        N=[len({points[z][i] for z in range(size) if mask>>z&1}) for i in range(m)]
        V=1
        for n in N:V*=n
        return Fraction(count,P),N,V
    values={A:stats(A) for A in range(1,1<<size)}
    removals=restrictions=0
    for A,(r,N,V) in values.items():
        assert all(r<=n for n in N)
        for U in panels:
            a=(A&U).bit_count()
            if 0<a<r:
                B=A&~U;assert B and values[B][0]>r
                removals+=1
        B=A
        while B:
            rb,Nb,Vb=values[B]
            # For integer volumes, the root inequality can be raised to 48m^2.
            K=max(N)
            if any(Nb[i]**(48*m)*K<=N[i]**(48*m) for i in range(m)):
                assert Vb**(48*m*m)<=V**(48*m*m-1)
                restrictions+=1
            B=(B-1)&A
    return dict(m=m,p=p,subsets=len(values),removals=removals,restrictions=restrictions)

if __name__=='__main__':
    print(json.dumps([case(2,2),case(2,3),case(3,2)],sort_keys=True))
    print('CORE_EXACT_OK')

