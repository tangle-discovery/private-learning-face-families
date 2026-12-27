"""Exhaustive binary-table supplement and a 42-chamber equality example."""
import json
from itertools import combinations
from functools import lru_cache


def tables(q, r):
    valid = []
    for mask in range(1, 1 << (q * q)):
        rows = [(mask >> (q * i)) & ((1 << q) - 1) for i in range(q)]
        if any(0 < u.bit_count() < r for u in rows):
            continue
        if any((a & b).bit_count() > 1 for a, b in combinations(rows, 2)):
            continue
        degrees = [sum(bool(u & (1 << j)) for u in rows) for j in range(q)]
        if any(0 < d < r for d in degrees):
            continue
        valid.append((mask.bit_count(), sum(bool(u) for u in rows),
                      sum(bool(d) for d in degrees)))
    return {"q": q, "r": r, "valid": len(valid),
            "spectrum": [list(x) for x in sorted(set(valid))]}


def torus():
    # Z^2 / <(4,-1),(1,5)>; its vertices are x+4y modulo 21.
    result = set()
    for x in range(21):
        for offsets in (((0, 0), (1, 0), (1, 1)),
                        ((0, 0), (0, 1), (1, 1))):
            t = [((x + a) + 4 * b) % 21 for a, b in offsets]
            result.add(tuple(sorted(t, key=lambda z: z % 3)))
    return sorted(result)


def check_torus(ts):
    assert len(ts) == 42
    sizes = [len({t[i] for t in ts}) for i in range(3)]
    assert sizes == [7, 7, 7]
    for i, j in combinations(range(3), 2):
        edges = {(t[i], t[j]) for t in ts}
        assert len(edges) == 21
        for a, b in combinations({t[i] for t in ts}, 2):
            n_a = {y for x, y in edges if x == a}
            n_b = {y for x, y in edges if x == b}
            assert len(n_a & n_b) <= 1
        for a, b in edges:
            assert sum(t[i] == a and t[j] == b for t in ts) == 2
    return sizes


def main():
    cases = [tables(q, r) for q, r in ((2, 2), (3, 2), (4, 2), (4, 3))]
    ts = torus()
    sizes = check_torus(ts)
    tops = sorted({t[2] for t in ts})
    rows = []
    for u in tops:
        points = {u}
        for t in ts:
            if t[2] == u:
                points.update(t)
        rows.append(sum(1 << v for v in points))
    vc = 0
    for d in range(1, len(rows).bit_length()):
        if any(len({tuple((row >> v) & 1 for v in selected) for row in rows}) == 2 ** d
               for selected in combinations(range(21), d)):
            vc = d
    columns = [sum(((row >> v) & 1) << j for j, row in enumerate(rows))
               for v in range(21)]
    full = (1 << len(rows)) - 1
    @lru_cache(None)
    def can(mask, depth):
        if depth == 0:
            return bool(mask)
        if mask.bit_count() < 2 ** depth:
            return False
        return any(can(mask & col, depth - 1) and can(mask & (full ^ col), depth - 1)
                   for col in columns if mask & col and mask & (full ^ col))
    ld = 0
    while can(full, ld + 1):
        ld += 1
    dims = [len(set(rows)), vc, ld]
    assert dims == [7, 2, 2]
    print(json.dumps({"cases": cases, "torus": ts, "sizes": sizes,
                      "binary_dimensions": dims}, sort_keys=True))


if __name__ == "__main__":
    main()

