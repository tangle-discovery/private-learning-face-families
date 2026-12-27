"""Block-word enumeration and formal associative coefficients; finite supplement."""
import itertools,json,functools
m=4;lam=4;n=lam**(m-1);B=n//m
blocks=[(0,)+p+(1,) for p in itertools.permutations(range(2,m))]
def lyndon(w):return all(w<w[j:] for j in range(1,len(w)))
def primitive(w):return all(w!=w[j:]+w[:j] for j in range(1,len(w)))
words=set();primitive_count=0
for indices in itertools.product(range(len(blocks)),repeat=B):
 w=sum((blocks[i] for i in indices),())
 if not primitive(w):continue
 primitive_count+=1
 words.add(min(w[j:]+w[:j] for j in range(n)))
chosen=sorted(words)[:10]
for w in chosen:
 assert lyndon(w) and all(w[j]!=w[(j+1)%n] for j in range(n))
 for start in range(n):
  colors=set()
  for length in range(1,n+1):
   colors.add(w[(start+length-1)%n])
   assert length<=lam**(len(colors)-1)
@functools.lru_cache(None)
def tree(w):
 if len(w)==1:return w[0]
 for cut in range(1,len(w)):
  if lyndon(w[cut:]):return (tree(w[:cut]),tree(w[cut:]),cut,len(w)-cut)
 raise AssertionError(w)
@functools.lru_cache(None)
def coef(t,w):
 if isinstance(t,int):return int(w==(t,))
 a,b,la,lb=t
 return coef(a,w[:la])*coef(b,w[la:])-coef(b,w[:lb])*coef(a,w[lb:])
matrix=[[coef(tree(a),b) for b in chosen] for a in chosen]
assert all(matrix[i][i]==1 and all(matrix[i][j]==0 for j in range(i)) for i in range(len(chosen)))
print(json.dumps(dict(m=m,Lambda=lam,C=n,blocks=len(blocks),primitive_block_words=primitive_count,lyndon_paths=len(words),matrix=matrix),sort_keys=True))
print('LYNDON_PATHS_OK')

# Separate v1 legal-join families with a unique final color.
def variants(colors,a,k):
 if len(colors)==1:return [(a,)]
 options=sorted(colors-{a}) if len(colors)==3 else [min(colors-{a})]
 answer=[]
 for b in options:
  left=variants(colors-{b},a,k);right=variants(colors-{a},b,k)
  choices=[left if j%2==0 else right for j in range(k)]
  answer.extend(sum(parts,()) for parts in itertools.product(*choices))
 return answer
v1=[]
for dim in (4,5):
 ws=sorted(w+(dim-1,) for w in variants(frozenset(range(dim-1)),0,3))
 assert len(ws)==len(set(ws))==2**(3**(dim-4))
 def right_tree(w):
  if len(w)==1:return w[0]
  return (w[0],right_tree(w[1:]),1,len(w)-1)
 matrix2=[[coef(right_tree(a),b) for b in ws] for a in ws]
 assert matrix2==[[int(i==j) for j in range(len(ws))] for i in range(len(ws))]
 v1.append(dict(m=dim,Lambda=3,R=len(ws[0]),directions=len(ws),words=ws))
print(json.dumps(v1,sort_keys=True))
print('V1_DIRECTIONS_OK')

