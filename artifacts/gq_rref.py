"""Independent small quadrangle and dimension check.

F_2 uses duads and perfect matchings, not vector geometry. F_3 uses
2-dimensional row-reduced subspaces, not spans of projective point pairs.
VC is checked by reachable trace partitions; LD by a depth decision game.
"""
from itertools import combinations, product
from functools import lru_cache
import json


def matchings(S):
    if not S:
        yield ()
        return
    a = min(S)
    for b in sorted(S - {a}):
        for rest in matchings(S - {a, b}):
            yield (frozenset([a, b]),) + rest


def doily():
    pts = list(map(frozenset, combinations(range(6), 2)))
    ids = {P: i for i, P in enumerate(pts)}
    lines = {frozenset(ids[x] for x in L) for L in matchings(set(range(6)))}
    return len(pts), lines


def rref_geometry(q):
    pts = [v for v in product(range(q), repeat=4) if any(v) and next(x for x in v if x) == 1]
    lines = set()
    for piv0, piv1 in combinations(range(4), 2):
        free = [(i,j) for i,piv in enumerate((piv0,piv1)) for j in range(piv+1,4) if j not in (piv0,piv1)]
        for entries in product(range(q), repeat=len(free)):
            basis = [[0]*4 for _ in range(2)]
            basis[0][piv0] = basis[1][piv1] = 1
            for (i,j),x in zip(free,entries): basis[i][j] = x
            u,v = basis
            if (u[0]*v[1]-u[1]*v[0]+u[2]*v[3]-u[3]*v[2]) % q:
                continue
            L = frozenset(k for k,w in enumerate(pts)
                          if all(w[j] == (w[piv0]*u[j]+w[piv1]*v[j]) % q for j in range(4)))
            assert len(L) == q+1
            lines.add(L)
    return len(pts), lines


def verify(n, lines):
    faces = [set(), *[{i} for i in range(n)], *map(set,lines), set(range(n))]
    rows = [tuple(i in F for F in faces) for i in range(n)]
    assert len(set(rows)) == n
    cuts = {frozenset(i for i,row in enumerate(rows) if row[j]) for j in range(len(faces))}

    def trace_partitions(blocks, start, depth):
        if depth == 0: return True
        if any(len(b) < (1 << depth) for b in blocks): return False
        for col in range(start, len(faces)):
            cut = frozenset(i for i,row in enumerate(rows) if row[col])
            nextblocks = [b & cut for b in blocks] + [b - cut for b in blocks]
            if all(nextblocks) and trace_partitions(nextblocks,col+1,depth-1): return True
        return False

    @lru_cache(None)
    def win(S, depth):
        if depth == 0: return bool(S)
        if len(S) < (1 << depth): return False
        for cut in cuts:
            A,B = S & cut, S-cut
            if A and B and win(A,depth-1) and win(B,depth-1): return True
        return False

    allrows = frozenset(range(n))
    vc=ld=0
    while trace_partitions([allrows],0,vc+1): vc+=1
    while win(allrows,ld+1): ld+=1
    # Independently inspect every two-rank interval of the face inclusion poset.
    ranks = [0] + [1]*n + [2]*len(lines) + [3]
    for a,A in enumerate(faces):
        for b,B in enumerate(faces):
            if ranks[b]-ranks[a] == 2 and A < B:
                middle = [F for F in faces if A < F < B]
                assert len(middle) == len(next(iter(lines)))
                assert all(x & y == A for x,y in combinations(middle,2))
    return dict(points=n, lines=len(lines), faces=len(faces), C=n, VC=vc, LD=ld)


if __name__ == '__main__':
    out = [verify(*doily()), verify(*rref_geometry(3))]
    assert [(x['C'],x['VC'],x['LD']) for x in out] == [(15,2,2),(40,2,2)]
    print(json.dumps(out,sort_keys=True))

