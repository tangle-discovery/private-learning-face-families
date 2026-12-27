"""Exact small symplectic quadrangles, constructed by spanning point pairs.

Prime fields only in this finite check. The written construction allows all
prime powers; no floating point or external package is used here.
"""
from itertools import product, combinations
from functools import lru_cache
import json


def normalize(v, p):
    a = next(x for x in v if x)
    return tuple(x * pow(a, -1, p) % p for x in v)


def quadrangle(p):
    points = sorted({normalize(v, p) for v in product(range(p), repeat=4) if any(v)})
    lookup = {v: i for i, v in enumerate(points)}

    def form(v, w):
        return (v[0]*w[1] - v[1]*w[0] + v[2]*w[3] - v[3]*w[2]) % p

    lines = set()
    for v, w in combinations(points, 2):
        if form(v, w):
            continue
        span = set()
        for a, b in product(range(p), repeat=2):
            if a or b:
                z = tuple((a*x+b*y) % p for x, y in zip(v, w))
                span.add(lookup[normalize(z, p)])
        lines.add(frozenset(span))
    return points, sorted(lines, key=lambda s: tuple(sorted(s)))


def dimensions(rows, ncols):
    M = len(rows)
    columns = [sum(((row >> j) & 1) << i for i, row in enumerate(rows)) for j in range(ncols)]
    full = (1 << M)-1

    @lru_cache(None)
    def ld(mask):
        if not mask:
            return -1
        best = 0
        for column in columns:
            yes = mask & column
            no = mask & (full ^ column)
            if yes and no:
                if min(yes.bit_count(), no.bit_count()) < (1 << best):
                    continue
                small, large = sorted((yes,no), key=int.bit_count)
                first = ld(small)
                if first < best:
                    continue
                best = max(best, 1 + min(first, ld(large)))
        return best

    vc = 0
    for d in range(1, M.bit_length()):
        shattered = False
        for cols in combinations(range(ncols), d):
            traces = {sum(((row >> col) & 1) << t for t, col in enumerate(cols)) for row in rows}
            if len(traces) == (1 << d):
                shattered = True
                break
        if not shattered:
            break
        vc = d
    return len(set(rows)), vc, ld(full)


def check(p):
    pts, lines = quadrangle(p)
    n = len(pts)
    U = frozenset(range(n))
    faces = [frozenset()] + [frozenset([i]) for i in range(n)] + lines + [U]
    face_set = set(faces)
    assert n == (p+1)*(p*p+1)
    assert len(lines) == n
    assert all(len(L) == p+1 for L in lines)
    assert all(sum(i in L for L in lines) == p+1 for i in range(n))
    assert all(A & B in face_set for A in faces for B in faces)
    for A, B, C in combinations(faces, 3):
        assert A & B & C in [A & B, A & C, B & C]
    rows = [sum((i in F) << j for j, F in enumerate(faces)) for i in range(n)]
    M, vc, ld = dimensions(rows, len(faces))
    assert (M, vc, ld) == (n, 2, 2)
    return dict(field=p, points=n, lines=len(lines), faces=len(faces), C=M, VC=vc, LD=ld)


if __name__ == '__main__':
    print(json.dumps([check(2), check(3)], sort_keys=True))

