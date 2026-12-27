"""Independent run-pattern construction and explicit tree certificates."""
from itertools import combinations
import json

def certificate(n1,n2):
    sizes=[n1,n2];queries=[]
    for axis,n in enumerate(sizes):
        for bits in range(1<<n):
            starts=sum(1 for i in range(n) if bits&(1<<i) and (i==0 or not bits&(1<<(i-1))))
            if starts<=1:queries.append((axis,bits))
    queries.sort()
    points=[(i,j) for i in range(n1) for j in range(n2)]
    truth=[]
    for i,j in points:
        row=0
        for q,(axis,bits) in enumerate(queries):
            value=i if axis==0 else j
            if value in [v for v in range(sizes[axis]) if bits&(1<<v)]:row+=1<<q
        truth.append(row)
    assert len(set(truth))==len(points)==n1*n2
    # Every five queries have three in one block. Exhaust every such triple.
    for axis in (0,1):
        positions=[q for q,(which,_) in enumerate(queries) if which==axis]
        for triple in combinations(positions,3):
            traces=set()
            for row in truth:
                traces.add(tuple((row>>q)&1 for q in triple))
            assert len(traces)<8
    witness=[queries.index(q) for q in [(0,3),(0,6),(1,3),(1,6)]]
    assert len({tuple((row>>q)&1 for q in witness) for row in truth})==16
    vc=4
    def tree(indices):
        varying=[a for a in (0,1) if len({points[i][a] for i in indices})>1]
        if not varying:
            assert len(indices)==1
            return 0,1
        axis=varying[0];values=sorted({points[i][axis] for i in indices})
        assert len(values)&(len(values)-1)==0
        chosen=set(values[:len(values)//2]);mask=sum(1<<v for v in chosen)
        q=queries.index((axis,mask))
        one=[i for i in indices if truth[i]&(1<<q)]
        zero=[i for i in indices if not truth[i]&(1<<q)]
        assert len(one)==len(zero)==len(indices)//2
        d0,l0=tree(zero);d1,l1=tree(one)
        assert d0==d1
        return d0+1,l0+l1
    ld,leaves=tree(list(range(len(points))))
    assert leaves==len(points)==1<<ld
    # Cardinality prohibits a deeper complete tree.
    return dict(n1=n1,n2=n2,domain=len(queries),concepts=len(points),VC=vc,LD=ld,queries=queries,rows=sorted(truth))

def main():return [certificate(4,4),certificate(4,8)]
if __name__=='__main__':print(json.dumps(main(),sort_keys=True))

