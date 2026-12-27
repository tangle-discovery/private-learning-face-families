"""Exact finite checks for point-indexed k-interval membership classes."""
from itertools import combinations
from functools import lru_cache
import json,random

def runs(mask,N):
    return sum(bool(mask&(1<<i)) and (i==0 or not(mask&(1<<(i-1)))) for i in range(N))

def solve(N,k):
    queries=[a for a in range(1<<N) if runs(a,N)<=k]
    upper=N.bit_length()-1
    while upper>0 and 1<<upper>2*k*upper+1:upper-=1
    vc=0;witness=[]
    @lru_cache(None)
    def static(parts,remaining):
        if remaining==0:return ()
        if any(a.bit_count()<1<<remaining for a in parts):return None
        threshold=1<<(remaining-1)
        for q in queries:
            split=tuple(sorted(b for a in parts for b in (a&q,a&~q)))
            if any(b.bit_count()<threshold for b in split):continue
            found=static(split,remaining-1)
            if found is not None:return (q,)+found
        return None
    for d in range(1,upper+1):
        found=static(((1<<N)-1,),d)
        if found is None:break
        vc=d;witness=found
    @lru_cache(None)
    def can(version,d):
        if d==0:return bool(version)
        if version.bit_count()<1<<d:return False
        for q in queries:
            a=version&q;b=version&~q
            if a and b and can(a,d-1) and can(b,d-1):return True
        return False
    full=(1<<N)-1;ld=0
    while can(full,ld+1):ld+=1
    return dict(N=N,k=k,C=N,domain=len(queries),VC=vc,LD=ld,witness=witness)

if __name__=='__main__':
    data=[solve(N,k) for N,k in [(4,1),(8,1),(8,2),(16,1),(16,2)]]
    assert [(x['VC'],x['LD']) for x in data]==[(2,2),(2,3),(3,3),(2,4),(4,4)]
    print(json.dumps(data,sort_keys=True));print('DUAL_INTERVALS_OK')
