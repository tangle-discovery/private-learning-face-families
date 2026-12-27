"""Independent row-neighborhood and clique enumeration; stdlib only."""
import json
from itertools import combinations, product
from functools import lru_cache


def graphs(q, r):
    allowed = [frozenset()]
    for s in range(r, q + 1):
        allowed.extend(frozenset(z) for z in combinations(range(q), s))
    spectrum = set()
    count = 0
    for rows in product(allowed, repeat=q):
        used = [a for a in rows if a]
        if not used or any(len(a.intersection(b)) >= 2 for a, b in combinations(used, 2)):
            continue
        columns = [sum(j in row for row in rows) for j in range(q)]
        if any(0 < d < r for d in columns):
            continue
        edges = sum(len(row) for row in rows)
        size = (edges, len(used), sum(d != 0 for d in columns))
        assert edges >= r * (1 + (r - 1) * r)
        assert min(size[1:]) >= 1 + (r - 1) * r
        spectrum.add(size)
        count += 1
    return {"q": q, "r": r, "valid": count,
            "spectrum": [list(x) for x in sorted(spectrum)]}


def cliques():
    neighbors = {v: {(v + d) % 21 for d in (1, -1, 4, -4, 5, -5)}
                 for v in range(21)}
    ts = []
    for a, b, c in combinations(range(21), 3):
        if b in neighbors[a] and c in neighbors[a] and c in neighbors[b]:
            assert len({a % 3, b % 3, c % 3}) == 3
            ts.append(tuple(sorted((a, b, c), key=lambda z: z % 3)))
    # Check no induced square in the entire graph, a stronger finite supplement.
    for a, b, c, d in combinations(range(21), 4):
        vertices = (a, b, c, d)
        degrees = [sum(w in neighbors[v] for w in vertices if w != v) for v in vertices]
        assert degrees != [2, 2, 2, 2]
    return sorted(ts)


def main():
    cases = [graphs(q, r) for q, r in ((2, 2), (3, 2), (4, 2), (4, 3))]
    ts = cliques()
    assert len(ts) == 42
    sizes = [len({t[i] for t in ts}) for i in range(3)]
    targets = [u for u in range(21) if u % 3 == 2]
    functions = []
    for u in targets:
        points = {u, *((u + d) % 21 for d in (1, -1, 4, -4, 5, -5))}
        functions.append(frozenset(points))
    partitions = [{i for i, f in enumerate(functions) if v in f} for v in range(21)]
    vc = 0
    for d in range(1, 3):
        for cols in combinations(partitions, d):
            blocks = [set(range(7))]
            for col in cols:
                blocks = [piece for block in blocks for piece in (block & col, block - col)
                          if piece]
            if len(blocks) == 2 ** d:
                vc = d
                break
    @lru_cache(None)
    def rank(version):
        members = set(version)
        choices = []
        for col in partitions:
            yes, no = members & col, members - col
            if yes and no:
                choices.append(1 + min(rank(tuple(sorted(yes))), rank(tuple(sorted(no)))))
        return max(choices, default=0)
    dims = [len(set(functions)), vc, rank(tuple(range(7)))]
    assert dims == [7, 2, 2]
    print(json.dumps({"cases": cases, "torus": ts, "sizes": sizes,
                      "binary_dimensions": dims}, sort_keys=True))


if __name__ == "__main__":
    main()

