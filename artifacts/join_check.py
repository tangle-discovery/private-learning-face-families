"""Exhaust every ordered DAG on <=6 vertices whose undirected graph is chordal.

All edges orient from larger to smaller index. Test unique least common upper
bounds whenever an upper bound exists. This supplements the written lemma.
"""
from itertools import combinations
import json


def chordal(adj,n):
    # Direct elimination: a finite graph is chordal iff every induced nonempty
    # subgraph has a simplicial vertex. This is implemented as simplicial peeling.
    remaining=(1<<n)-1
    while remaining:
        chosen=None
        for v in range(n):
            if not (remaining>>v)&1:continue
            nbr=adj[v]&remaining
            if all((adj[w]&nbr)==(nbr^(1<<w)) for w in range(n) if (nbr>>w)&1):
                chosen=v;break
        if chosen is None:return False
        remaining ^=1<<chosen
    return True


def check(n):
    edges=list(combinations(range(n),2));accepted=0
    for mask in range(1<<len(edges)):
        adj=[0]*n
        for i,(u,v) in enumerate(edges):
            if (mask>>i)&1:adj[u] |=1<<v;adj[v] |=1<<u
        if not chordal(adj,n):continue
        accepted+=1
        below=[1<<i for i in range(n)]
        for v in range(n):
            for u in range(v):
                if (adj[v]>>u)&1:below[v] |=below[u]
        for a,b in combinations(range(n),2):
            upper=[x for x in range(n) if (below[x]>>a)&1 and (below[x]>>b)&1]
            minimal=[x for x in upper if not any(y!=x and (below[x]>>y)&1 for y in upper)]
            assert len(minimal)<=1,(n,mask,a,b,upper,minimal)
            if minimal:
                assert all((below[x]>>minimal[0])&1 for x in upper)
    return {'vertices':n,'ordered_graphs':1<<len(edges),'chordal':accepted}


if __name__=='__main__':
    import pathlib,types
    result=[check(n) for n in range(1,7)]
    path=pathlib.Path('artifacts/join_cycles.py')
    other=types.ModuleType('independent_join_cycles')
    exec(compile(path.read_text(),str(path),'exec'),other.__dict__)
    assert result==[other.check(n) for n in range(1,7)]
    print('JOIN_CHECK_OK '+json.dumps(result,sort_keys=True))

