"""Independent endpoint construction and static witnesses / ordered LD tree."""
from itertools import combinations
from math import comb
import json

def gray_path(d,k):
    total=1<<d;seen={0};path=[0];ones=[0]*d
    def visit():
        if len(path)==total:return True
        current=path[-1]
        moves=[]
        for j in range(d):
            nxt=current^(1<<j)
            if nxt not in seen and (not(nxt&(1<<j)) or ones[j]<k):
                onward=sum((nxt^(1<<i)) not in seen for i in range(d))
                moves.append((onward,j,nxt))
        for _,j,nxt in sorted(moves):
            add=bool(nxt&(1<<j));ones[j]+=add
            seen.add(nxt);path.append(nxt)
            if visit():return True
            path.pop();seen.remove(nxt);ones[j]-=add
        return False
    assert visit(),(d,k)
    return path

def solve(N,k):
    queries={tuple(0 for _ in range(N))}
    for r in range(1,k+1):
        for endpoints in combinations(range(N+1),2*r):
            query=tuple(int(any(a<=t<b for a,b in zip(endpoints[::2],endpoints[1::2])))
                        for t in range(N))
            queries.add(query)
    assert len(queries)==sum(comb(N+1,2*r) for r in range(k+1))
    upper=min(N.bit_length()-1, next((d-1 for d in range(1,100) if 2**d>2*k*d+1),99))
    # For these particular cases a Hamiltonian Gray path attains the rigorous upper bound.
    path=gray_path(upper,k)
    witness=[tuple((path[t]>>j)&1 if t<len(path) else 0 for t in range(N)) for j in range(upper)]
    assert all(q in queries for q in witness)
    assert len({tuple(q[t] for q in witness) for t in range(N)})==2**upper
    depth=N.bit_length()-1
    def ordered_tree(candidates,d):
        if d==0:return bool(candidates)
        split=len(candidates)//2
        a,b=candidates[:split],candidates[split:]
        boundary=a[-1]
        query=tuple(int(t<=boundary) for t in range(N))
        assert query in queries
        assert all(query[t] for t in a) and all(not query[t] for t in b)
        return ordered_tree(a,d-1) and ordered_tree(b,d-1)
    assert ordered_tree(tuple(range(2**depth)),depth)
    return dict(N=N,k=k,C=N,domain=len(queries),VC=upper,LD=depth)

if __name__=='__main__':
    print(json.dumps([solve(N,k) for N,k in [(4,1),(8,1),(8,2),(16,1),(16,2)]],sort_keys=True))
    print('DUAL_INTERVALS_INDEPENDENT_OK')
