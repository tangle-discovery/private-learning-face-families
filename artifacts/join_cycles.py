"""Independent graph supplement: explicit induced-cycle enumeration and DFS."""
from itertools import combinations
import json


def check(n):
    pairs=list(combinations(range(n),2));total=0
    for mask in range(2**len(pairs)):
        neighbors=[set() for _ in range(n)]
        for bit,(a,b) in enumerate(pairs):
            if mask & 2**bit:neighbors[a].add(b);neighbors[b].add(a)
        bad=False
        for size in range(4,n+1):
            for chosen in combinations(range(n),size):
                S=set(chosen)
                if any(len(neighbors[v]&S)!=2 for v in S):continue
                seen={chosen[0]};stack=[chosen[0]]
                while stack:
                    v=stack.pop()
                    for w in neighbors[v]&S-seen:seen.add(w);stack.append(w)
                if seen==S:bad=True;break
            if bad:break
        if bad:continue
        total+=1
        descendants=[]
        for v in range(n):
            seen={v};stack=[v]
            while stack:
                x=stack.pop()
                for y in neighbors[x]:
                    if y<x and y not in seen:seen.add(y);stack.append(y)
            descendants.append(seen)
        for a,b in pairs:
            common=[v for v in range(n) if {a,b}<=descendants[v]]
            if common:
                least=[v for v in common if all(v in descendants[w] for w in common)]
                assert len(least)==1
    return {'vertices':n,'ordered_graphs':2**len(pairs),'chordal':total}


if __name__=='__main__':
    print('JOIN_CYCLES_OK '+json.dumps([check(n) for n in range(1,7)],sort_keys=True))

