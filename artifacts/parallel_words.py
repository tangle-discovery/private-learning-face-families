"""Exact free-coordinate parallel classes in two finite power lifts."""
from itertools import product
import json,hashlib

def certificate(r):
    words=list(product(range(r),repeat=4))
    axes=((0,1),(1,2),(2,3),(0,3))
    groups=[]
    for free in axes:
        fixed=tuple(i for i in range(4) if i not in free)
        blocks=[]
        for values in product(range(r),repeat=2):
            block=[i for i,w in enumerate(words) if all(w[j]==v for j,v in zip(fixed,values))]
            assert len(block)==r*r
            blocks.append(block)
        assert sorted(i for b in blocks for i in b)==list(range(r**4))
        assert len(blocks)==r*r
        for i in range(r**4):
            containing=[b for b in blocks if i in b]
            visible=[b for b in blocks if i not in b]
            assert len(containing)==1 and len(visible)==r*r-1
        groups.append(sorted(blocks))
    allblocks={tuple(b) for g in groups for b in g}
    assert len(allblocks)==4*r*r
    canonical=sorted(groups)
    digest=hashlib.sha256(json.dumps(canonical,separators=(',',':')).encode()).hexdigest()
    return dict(r=r,points=r**4,coatoms=len(allblocks),parallel_classes=4,blocks_per_class=r*r,block_size=r*r,binary_key_entropy_lower_bound_bits=r*r,blocks_sha256=digest,canonical_blocks=canonical)

def main():
    return [certificate(r) for r in (2,3)]

if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True))

