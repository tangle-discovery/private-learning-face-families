"""Direct truth-table dimensions for two full products of dual intervals."""
from itertools import product
from functools import lru_cache
import json

def certificate(n1,n2):
    targets=list(product(range(n1),range(n2)))
    queries=[]
    for axis,n in enumerate((n1,n2)):
        masks={0}
        for lo in range(n):
            for hi in range(lo,n):masks.add(sum(1<<i for i in range(lo,hi+1)))
        queries.extend((axis,a) for a in masks)
    queries.sort()
    rows=sorted({sum(((mask>>point[axis])&1)<<j for j,(axis,mask) in enumerate(queries)) for point in targets})
    assert len(rows)==n1*n2
    full=(1<<len(rows))-1
    columns=sorted({sum(((row>>j)&1)<<i for i,row in enumerate(rows)) for j in range(len(queries))})
    nonconstant=[c for c in columns if c not in (0,full)]
    def shattered(depth):
        def visit(start,parts,left):
            if left==0:return True
            if min(p.bit_count() for p in parts)<(1<<left):return False
            for j in range(start,len(nonconstant)):
                c=nonconstant[j];splits=[]
                for p in parts:
                    a,b=p&c,p&(full^c)
                    if not a or not b:break
                    splits.extend((a,b))
                else:
                    if visit(j+1,tuple(splits),left-1):return True
            return False
        return visit(0,(full,),depth)
    vc=0
    while shattered(vc+1):vc+=1
    @lru_cache(None)
    def dimension(s):
        if s.bit_count()<=1:return 0
        best=0
        for c in nonconstant:
            a,b=s&c,s&(full^c)
            if a and b:best=max(best,1+min(dimension(a),dimension(b)))
        return best
    ld=dimension(full)
    return dict(n1=n1,n2=n2,domain=len(queries),concepts=len(rows),VC=vc,LD=ld,queries=queries,rows=rows)

def main():return [certificate(4,4),certificate(4,8)]
if __name__=='__main__':print(json.dumps(main(),sort_keys=True))

