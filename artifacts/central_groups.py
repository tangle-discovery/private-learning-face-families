"""Matrix group checks: Jordan affine p-groups and their central quotient."""
from itertools import product
import json

def check():
 out=[]
 for p in (3,5):
  n=4;one=tuple(int(i==j) for i in range(n) for j in range(n))
  def mul(a,b):return tuple(sum(a[i*n+k]*b[k*n+j] for k in range(n))%p for i in range(n) for j in range(n))
  aa=list(one);aa[1]=aa[6]=1;aa=tuple(aa)
  bb=list(one);bb[11]=1;bb=tuple(bb)
  def powers(g):
   r=[one]
   for _ in range(p-1):r.append(mul(r[-1],g))
   assert mul(r[-1],g)==one
   return r
  H=[powers(aa),powers(bb)];gens=[aa,bb];group={one};todo=[one]
  while todo:
   x=todo.pop()
   for g in gens:
    y=mul(x,g)
    if y not in group:group.add(y);todo.append(y)
  # The (0,3) matrix coordinate is the central direction to remove.
  def proj(a):
   v=list(a);v[3]=0;return tuple(v)
  quotient={proj(a) for a in group}
  def qm(a,b):return proj(mul(a,b))
  union=set(H[0]+H[1]);bad={one};layer={one}
  for _ in range(4):layer={mul(a,b) for a in layer for b in union};bad|=layer
  killed={a for a in bad if proj(a)==one}
  assert killed=={one}
  def cosets(G,hs,multiplication):
   cos=[sorted({tuple(sorted(multiplication(g,h) for h in sub)) for g in G}) for sub in hs]
   edge=[]
   for i,a in enumerate(cos[0]):
    sa=set(a)
    for j,b in enumerate(cos[1]):
     if sa.intersection(b):edge.append((i,j))
   adj=[set() for _ in cos[0]]
   for a,b in edge:adj[a].add(b)
   from itertools import combinations
   squares=sum(len(adj[a]&adj[b])*(len(adj[a]&adj[b])-1)//2 for a,b in combinations(range(len(adj)),2))
   return [len(x) for x in cos],len(edge),squares
  original=cosets(group,H,mul);reduced=cosets(quotient,[[proj(x) for x in h] for h in H],qm)
  assert len(group)==p**4 and len(quotient)==p**3
  assert original[2]==reduced[2]==0
  out.append(dict(p=p,group=len(group),quotient=len(quotient),bad=len(bad),protected_kernel=1,original=original,reduced=reduced))
 return out
if __name__=='__main__':print(json.dumps(check(),sort_keys=True))

