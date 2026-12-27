---
kind: evidence
---

```python
"""Coordinate-mask construction of the small coatom-compression examples."""
from itertools import combinations,product
from functools import lru_cache
import json

def family(lift):
 base={0,15,*[1<<i for i in range(4)],*[sum(1<<j for j in (i,(i+1)%4)) for i in range(4)]}
 if not lift:return 4,sorted(base)
 words=list(product(range(2),repeat=4));F={0}
 for free in base:
  fixed=[i for i in range(4) if not free>>i&1]
  for values in product(range(2),repeat=len(fixed)):
   F.add(sum(1<<j for j,w in enumerate(words) if all(w[i]==a for i,a in zip(fixed,values))))
 return 16,sorted(F)

def examine(lift):
 n,F=family(lift);U=(1<<n)-1;co=[a for a in F if a!=U and not any(a!=b!=U and a&b==a for b in F)]
 covers=[(a,b) for a in F for b in F if a!=b and a&b==a and not any(a!=c!=b and a&c==a and c&b==c for c in F)]
 heights={0:0}
 for a in sorted(F,key=int.bit_count):
  if a:heights[a]=1+max(heights[b] for b,c in covers if c==a)
 assert all(heights[b]==heights[a]+1 for a,b in covers)
 for a,b in covers:assert any(a&c==a and b&c!=b for c in co)
 for a in F:
  for b in F:
   if a&b==a and heights[b]-heights[a]==2:assert sum(a<c<b and a&c==a and c&b==c for c in F)==2
 for a in F:
  supers=[c for c in co if a&c==a]
  z=U
  for c in supers:z&=c
  assert z==a
  assert a==U or a in co or any(c&d==a for c,d in combinations(co,2))
 J={}
 for a in F:
  for b in F:
   assert a&b in F
   upper=[c for c in F if (a|b)&c==a|b]
   J[a,b]=min(upper,key=int.bit_count)
 for a,b,c in combinations(F,3):
  assert a&b&c in (a&b,a&c,b&c)
  assert J[J[a,b],c] in (J[a,b],J[a,c],J[b,c])
 rows=[sum(((a>>i)&1)<<j for j,a in enumerate(F)) for i in range(n)]
 vc=0
 for k in (1,2,3):
  if any(len({sum(((row>>j)&1)<<t for t,j in enumerate(cols)) for row in rows})==1<<k for cols in combinations(range(len(F)),k)):vc=k
  else:break
 cuts=F
 @lru_cache(None)
 def ld(S):
  if S.bit_count()<2:return 0
  best=0
  for c in cuts:
   a=S&c;b=S^a
   if a and b and min(a.bit_count(),b.bit_count())>=1<<best:
    k=ld(a)
    if k>=best:best=max(best,1+min(k,ld(b)))
  return best
 import hashlib
 signature=hashlib.sha256(json.dumps(sorted(F)).encode()).hexdigest()
 return dict(face_sha256=signature,points=n,faces=len(F),coatoms=len(co),covers=len(covers),rank=heights[U],concepts=len(set(rows)),VC=vc,LD=ld(U))
if __name__=='__main__':print(json.dumps([examine(False),examine(True)],sort_keys=True))

```
