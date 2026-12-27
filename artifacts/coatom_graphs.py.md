---
kind: evidence
---

```python
"""Independent graph/cell construction and depth-game checks."""
from itertools import combinations,product
from functools import lru_cache
import json

def cells(lift):
 cycle={frozenset((i,(i+1)%4)) for i in range(4)}
 if not lift:
  vertices=set(range(4));return vertices,{frozenset(),frozenset(vertices),*map(frozenset,({i} for i in vertices)),*cycle}
 vertices=set(range(16));F={frozenset(),frozenset(vertices),*[frozenset((i,)) for i in vertices]}
 # Edges of Q4 and the square cells whose two varying axes are adjacent in C4.
 for v in vertices:
  for i in range(4):F.add(frozenset((v,v^(1<<i))))
  for axes in cycle:
   i,j=sorted(axes);F.add(frozenset((v,v^(1<<i),v^(1<<j),v^(1<<i)^(1<<j))))
 return vertices,F

def examine(lift):
 vertices,fs=cells(lift);top=frozenset(vertices);bottom=frozenset();F=sorted(fs,key=lambda x:(len(x),tuple(sorted(x))))
 co={a for a in F if a<top and all(not a<b<top for b in F)}
 covers=[(a,b) for a in F for b in F if a<b and not any(a<c<b for c in F)]
 def meet(xs):return frozenset.intersection(top,*xs)
 def join(xs):return meet([z for z in F if all(a<=z for a in xs)])
 for a in F:
  assert meet([c for c in co if a<=c])==a
  assert any(meet(cs)==a for k in (0,1,2) for cs in combinations(co,k))
 for a,b in covers:assert any(a<=c and not b<=c for c in co)
 for triple in combinations(F,3):
  assert meet(triple) in [meet(pair) for pair in combinations(triple,2)]
  assert join(triple) in [join(pair) for pair in combinations(triple,2)]
 @lru_cache(None)
 def levels(a):return frozenset({0}) if a==bottom else frozenset(1+d for x,y in covers if y==a for d in levels(x))
 assert all(len(levels(a))==1 for a in F)
 for a in F:
  for b in F:
   if a<=b and next(iter(levels(b)))-next(iter(levels(a)))==2:assert sum(a<c<b for c in F)==2
 @lru_cache(None)
 def depth(S,d):
  if len(S)<1<<d:return False
  if not d:return bool(S)
  return any(depth(S&x,d-1) and depth(S-x,d-1) for x in F if S&x and S-x)
 ld=0
 while depth(top,ld+1):ld+=1
 def traces(blocks,start,d):
  if not d:return True
  for k in range(start,len(F)):
   nxt=[b&F[k] for b in blocks]+[b-F[k] for b in blocks]
   if all(nxt) and traces(nxt,k+1,d-1):return True
  return False
 vc=0
 while traces([top],0,vc+1):vc+=1
 import hashlib
 signature=hashlib.sha256(json.dumps(sorted(sum(1<<i for i in f) for f in F)).encode()).hexdigest()
 return dict(face_sha256=signature,points=len(vertices),faces=len(F),coatoms=len(co),covers=len(covers),rank=next(iter(levels(top))),concepts=len({tuple(i in f for f in F) for i in vertices}),VC=vc,LD=ld)
if __name__=='__main__':print(json.dumps([examine(False),examine(True)],sort_keys=True))

```
