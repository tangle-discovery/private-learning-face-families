"""Independent full enumeration from rooted-tree local rotations, not BFS."""
from itertools import product, combinations
from functools import lru_cache
import json, random


def solve(m, p):
    leaves=list(product(range(p),repeat=m))
    leaf_id={x:i for i,x in enumerate(leaves)}
    nodes=[x for depth in range(m) for x in product(range(p),repeat=depth)]
    node_id={x:i for i,x in enumerate(nodes)}
    labelings=list(product(range(p),repeat=len(nodes)))
    permutations=[]
    for labels in labelings:
        permutations.append(tuple(leaf_id[tuple((x[j]+labels[node_id[x[:j]]])%p
                                                 for j in range(m))] for x in leaves))
    index={g:i for i,g in enumerate(permutations)}
    assert len(index)==p**sum(p**j for j in range(m))
    layers=[]
    for omit in range(m):
        active={i for i,x in enumerate(nodes) if len(x)<omit or
                (len(x)>omit and x[omit]==0)}
        subgroup=[permutations[i] for i,labels in enumerate(labelings)
                  if all(labels[j]==0 for j in range(len(nodes)) if j not in active)]
        colors=[-1]*len(permutations); count=0
        for i,g in enumerate(permutations):
            if colors[i]>=0:continue
            for h in subgroup:
                k=index[tuple(g[t] for t in h)]
                assert colors[k] in (-1,count)
                colors[k]=count
            count+=1
        assert all(c>=0 for c in colors)
        layers.append((count,colors))
    # A boolean relation matrix, with relational composition between levels.
    incidence=[]
    for j in range(m-1):
        relation=[set() for _ in range(layers[j][0])]
        for k in range(len(permutations)):
            relation[layers[j][1][k]].add(layers[j+1][1][k])
        incidence.append(relation)
    reachable=[{x} for x in range(layers[0][0])]
    for relation in incidence:
        reachable=[set().union(*(relation[x] for x in old)) for old in reachable]
    rows=sorted(set(tuple(int(j in reached) for j in range(layers[-1][0]))
                    for reached in reachable))
    columns=sorted(set(tuple(row[j] for row in rows) for j in range(len(rows[0]))))
    vc=0
    witness=None
    rng=random.Random(20261220)
    for d in range(1,len(rows).bit_length()):
        trial=[tuple(rng.sample(range(len(columns)),d)) for _ in range(1000)]
        candidates=iter(trial)
        found=None
        for chosen in candidates:
            traces={tuple(row[j] for j in chosen) for row in zip(*columns)}
            if len(traces)==2**d:
                found=chosen;break
        if found is None:
            for chosen in combinations(range(len(columns)),d):
                traces={tuple(row[j] for j in chosen) for row in zip(*columns)}
                if len(traces)==2**d:
                    found=chosen;break
        if found is None:break
        vc=d;witness=found
    if (m,p)==(2,3):
        # Two distinct positive nonconstant queries determine a unique target.
        nontrivial=[{i for i,b in enumerate(col) if b} for col in columns
                    if 0<sum(col)<len(rows)]
        assert all(len(a&b)<=1 for a,b in combinations(nontrivial,2))
        assert vc==2
        ld=2
    else:
        # The shattered static set already meets the leaf-count upper bound.
        assert len(rows)==2**vc
        ld=vc
    return dict(m=m,p=p,G=len(permutations),atoms=layers[0][0],tops=layers[-1][0],
                C=len(rows),VC=vc,LD=ld,
                query_types=len(columns),witness=witness)


if __name__=='__main__':
    data=[solve(m,p) for m,p in ((2,3),(3,2),(4,2))]
    assert [(x['C'],x['VC'],x['LD']) for x in data]==[(27,2,2),(8,3,3),(16,4,4)]
    print(json.dumps(data,sort_keys=True))
    print('WREATH_INDEPENDENT_OK')
