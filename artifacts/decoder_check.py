"""Exhaustive finite supplements to the coordinate-free decoder proof.

Check all families on up to four points that contain the empty and full sets,
are meet-closed, and have meet breadth at most two; check every survivor
subfamily and every possible hidden member. The all-n proof is in proof.md.
"""
from itertools import combinations
import json


def decode(S,full):
    centers=[a for a in S if all(a&b for b in S)]
    common=full
    for a in centers:common &=a
    if not S or not centers or not common:return full & -full
    return common & -common


def check(n):
    full=(1<<n)-1
    families=cases=0
    for mask in range(1 << (full-1)):
        F=[0,full]+[i for i in range(1,full) if (mask>>(i-1))&1]
        fs=set(F)
        if any(a&b not in fs for a in F for b in F): continue
        if any(a&b&c not in (a&b,a&c,b&c) for a,b,c in combinations(F,3)): continue
        families+=1
        proper=[a for a in F if a and a!=full]
        for smask in range(1<<len(proper)):
            S=[a for j,a in enumerate(proper) if (smask>>j)&1]
            atom=decode(S,full)
            assert atom and not(atom & (atom-1)) and atom&full==atom
            centers=[a for a in S if all(a&b for b in S)]
            if not centers: continue
            common=full
            for a in centers: common &=a
            assert common
            assert atom==common & -common
            for hidden in S:
                if all(hidden & b for b in S):
                    assert atom & hidden
                    cases+=1
    return {'points':n,'families':families,'hidden_survivor_cases':cases}


if __name__=='__main__':
    out=[check(n) for n in range(1,5)]
    # Pairwise intersections alone do not suffice without the Helly condition.
    bad=[0b011,0b101,0b110]
    assert all(a&b for a,b in combinations(bad,2)) and not (bad[0]&bad[1]&bad[2])
    print('DECODER_CHECK_OK '+json.dumps(out,sort_keys=True))
