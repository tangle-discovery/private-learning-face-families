"""Formal-word supplement for the retractible-group obstruction; stdlib only."""
import json
from collections import defaultdict


def reduce_word(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def inv(word):
    return [-x for x in word[::-1]]


def comm(a, b):
    return reduce_word(a + b + inv(a) + inv(b))


def mul(a, b):
    out = defaultdict(int)
    for u, x in a.items():
        for v, y in b.items():
            out[u + v] += x * y
    return {u: x for u, x in out.items() if x}


def bracket(a, b):
    out = defaultdict(int, mul(a, b))
    for u, x in mul(b, a).items():
        out[u] -= x
    return {u: x for u, x in out.items() if x}


def main():
    word = comm([1], [2])
    poly = bracket({(0,): 1}, {(1,): 1})
    expected = (0, 1)
    cases = []
    for k in range(4):
        degree = 3 * 2 ** k - 1
        bound = (16 * 4 ** k - 4) // 3
        assert word and len(word) <= bound
        assert sum(x == 1 for x in word) == sum(x == -1 for x in word)
        assert sum(x == 2 for x in word) == sum(x == -2 for x in word)
        assert min(poly) == expected
        assert len(expected) == degree
        assert poly[expected] == (1 if k == 0 else -1)
        assert all(len(u) == degree for u in poly)
        cases.append({"k": k, "degree": degree, "bound": bound,
                      "reduced_length": len(word), "leading_word": list(expected),
                      "leading_coefficient": poly[expected], "terms": len(poly)})
        if k < 3:
            word = comm(word, reduce_word([1] + word + [-1]))
            poly = bracket(poly, bracket({(0,): 1}, poly))
            expected = (0,) + expected + expected
    print(json.dumps({"cases": cases}, sort_keys=True))


if __name__ == "__main__":
    main()

