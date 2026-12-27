"""Independent finite vector-map checks for the central compression lemma."""
from itertools import product
import json

def rank(rows,p):
 a=[list(r) for r in rows];k=0
 for j in range(len(a[0]) if a else 0):
  pivot=next((i for i in range(k,len(a)) if a[i][j]%p),None)
  if pivot is None:continue
  a[k],a[pivot]=a[pivot],a[k];q=pow(a[k][j]%p,-1,p);a[k]=[x*q%p for x in a[k]]
  for i in range(len(a)):
   if i!=k:
    q=a[i][j];a[i]=[(x-q*y)%p for x,y in zip(a[i],a[k])]
  k+=1
 return k

def check():
 records=[]
 for p,D,t in ((2,3,1),(2,3,2),(3,2,1)):
  vectors=[v for v in product(range(p),repeat=D) if any(v)]
  # Exhaust all nonempty bad sets of size strictly below p**t.
  from itertools import combinations
  tests=successes=0
  maps=list(product(range(p),repeat=D*t))
  for size in range(1,min(len(vectors),p**t-1)+1):
   for bad in combinations(vectors,size):
    tests+=1
    for flat in maps:
     rows=[flat[i*D:(i+1)*D] for i in range(t)]
     if all(any(sum(x*y for x,y in zip(row,v))%p for row in rows) for v in bad):
      assert rank(rows,p)<=t;successes+=1;break
    else:raise AssertionError((p,D,t,bad))
  records.append(dict(p=p,D=D,t=t,bad_sets=tests,successful_maps=successes))
 return records
if __name__=='__main__':print(json.dumps(check(),sort_keys=True))

