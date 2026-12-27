"""Independent coordinate construction of the same finite quotient examples."""
from itertools import product,combinations
from collections import deque
import json

def check():
 out=[]
 for p in (3,5):
  # Coordinates (s,x,y,z): a^s in the linear factor, b=(0,0,0,1).
  # T^s(x,y,z)=(x+s*y+binom(s,2)*z,y+s*z,z).
  def mul(a,b):
   s,x,y,z=a;t,u,v,w=b
   return ((s+t)%p,(x+u+s*v+s*(s-1)//2*w)%p,(y+v+s*w)%p,(z+w)%p)
  identity=(0,0,0,0);a=(1,0,0,0);b=(0,0,0,1)
  H=[{(s,0,0,0) for s in range(p)},{(0,0,0,z) for z in range(p)}]
  group=set(product(range(p),repeat=4))
  def projection(g):s,x,y,z=g;return (s,0,y,z)
  quot={projection(g) for g in group}
  def qm(x,y):return projection(mul(x,y))
  union=set.union(*H);bad={identity};current={identity}
  for _ in range(4):current={mul(x,y) for x in current for y in union};bad.update(current)
  assert sum(projection(x)==identity for x in bad)==1
  def graph(G,subgroups,op):
   indices=[];parts=[]
   for sub in subgroups:
    idx={};cells=[]
    for g in sorted(G):
     if g in idx:continue
     cell={op(g,h) for h in sub};j=len(cells);cells.append(cell)
     for x in cell:idx[x]=j
    indices.append(idx);parts.append(cells)
   edges={(indices[0][g],indices[1][g]) for g in G}
   neighborhoods={i:set() for i in range(len(parts[0]))}
   for i,j in edges:neighborhoods[i].add(j)
   squares=0
   for a,b in combinations(neighborhoods,2):
    common=neighborhoods[a]&neighborhoods[b]
    squares+=sum(1 for _ in combinations(common,2))
   return [len(x) for x in parts],len(edges),squares
  out.append(dict(p=p,group=len(group),quotient=len(quot),bad=len(bad),protected_kernel=1,original=graph(group,H,mul),reduced=graph(quot,[{projection(x) for x in h} for h in H],qm)))
 return out
if __name__=='__main__':print(json.dumps(check(),sort_keys=True))

