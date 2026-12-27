"""Independent necklace enumeration and homogeneous sparse matrix brackets."""
from itertools import product
from functools import lru_cache
import json
size=64
# The two blocks are ordered lexicographically; each contains color 0 once, at its start.
block_text=['0231','0321']
necklaces=[];primitive_count=0
for bits in product('01',repeat=16):
 s=''.join(bits)
 if any(s==s[k:]+s[:k] for k in range(1,16)):continue
 primitive_count+=1
 if s!=min(s[k:]+s[:k] for k in range(16)):continue
 necklaces.append(''.join(block_text[int(b)] for b in s))
necklaces.sort();targets=necklaces[:10]
@lru_cache(None)
def bracket_structure(word):
 if len(word)==1:return int(word)
 suffix=min(word[k:] for k in range(1,len(word)))
 cut=len(word)-len(suffix)
 return (bracket_structure(word[:cut]),bracket_structure(suffix),cut,len(suffix))
def evaluate(node,colors):
 if isinstance(node,int):return 1,[int(c==str(node)) for c in colors]
 a,b,da,db=node
 xa,ma=evaluate(a,colors);xb,mb=evaluate(b,colors)
 assert (xa,xb)==(da,db)
 # M_a has entries only on superdiagonal da, and M_b only on db.
 vals=[ma[i]*mb[i+da]-mb[i]*ma[i+db] for i in range(len(colors)-da-db+1)]
 return da+db,vals
matrix=[]
for word in targets:
 row=[]
 for target in targets:
  d,entries=evaluate(bracket_structure(word),target)
  assert d==size and len(entries)==1
  row.append(entries[0])
 matrix.append(row)
assert all(matrix[i][i]==1 and all(matrix[i][j]==0 for j in range(i)) for i in range(10))
print(json.dumps(dict(m=4,Lambda=4,C=64,blocks=2,primitive_block_words=primitive_count,lyndon_paths=len(necklaces),matrix=matrix),sort_keys=True))
print('LYNDON_MATRICES_OK')

# Direct finite-group check, without expanding an exponentially long commutator word.
def group_check(target,p):
 def multiply(U,V):
  answer=dict(U)
  for key,value in V.items():answer[key]=(answer.get(key,0)+value)%p
  byrow={}
  for (i,j),value in V.items():byrow.setdefault(i,[]).append((j,value))
  for (i,k),value in U.items():
   for j,value2 in byrow.get(k,[]):
    key=(i,j);answer[key]=(answer.get(key,0)+value*value2)%p
  return {key:value for key,value in answer.items() if value}
 @lru_cache(None)
 def pair(node):
  if isinstance(node,int):
   U={(i,i+1):1 for i,c in enumerate(target) if c==str(node)}
   return U,{key:p-1 for key in U}
  a,b,_,_=node;A,Ai=pair(a);B,Bi=pair(b)
  forward=multiply(multiply(multiply(A,B),Ai),Bi)
  backward=multiply(multiply(multiply(B,A),Bi),Ai)
  return forward,backward
 U,Ui=pair(bracket_structure(target))
 assert U=={(0,len(target)):1}
 assert Ui=={(0,len(target)):p-1}
for word in targets[:3]:
 for prime in (2,3,5):group_check(word,prime)
print('LYNDON_GROUP_WORDS_OK')

v1=[]
for dim in (4,5):
 count=3**(dim-4);words=[]
 for decisions in product((0,1),repeat=count):
  cursor=iter(decisions);requests=[(frozenset(range(dim-1)),0)];out=[]
  while requests:
   colors,a=requests.pop()
   if len(colors)==1:out.append(a);continue
   possible=sorted(colors-{a})
   b=possible[next(cursor)] if len(colors)==3 else possible[0]
   for j in (2,1,0):requests.append((colors-{b},a) if j%2==0 else (colors-{a},b))
  try:next(cursor);raise AssertionError('unused choice')
  except StopIteration:pass
  words.append(tuple(out+[dim-1]))
 words.sort()
 def node(w):
  q=w[-1];length=1
  for a in w[-2::-1]:q=(a,q,1,length);length+=1
  return q
 matrix2=[]
 for a in words:
  matrix2.append([evaluate(node(a),''.join(map(str,b)))[1][0] for b in words])
 assert matrix2==[[int(i==j) for j in range(len(words))] for i in range(len(words))]
 v1.append(dict(m=dim,Lambda=3,R=len(words[0]),directions=len(words),words=words))
print(json.dumps(v1,sort_keys=True))
print('V1_DIRECTIONS_MATRICES_OK')

