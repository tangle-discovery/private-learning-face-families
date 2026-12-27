"""Independent stack path construction and integer matrix commutators."""
import json

CASES=((2,12),(3,3),(3,18),(4,3),(4,4))

def check(m,lam):
    k=2*((lam-1)//2)+1
    requests=[(frozenset(range(m-1)),0)];word=[]
    while requests:
        colors,a=requests.pop()
        if len(colors)==1:word.append(a);continue
        b=sorted(colors-{a})[0]
        for i in reversed(range(k)):
            requests.append((colors-{b},a) if i%2==0 else (colors-{a},b))
    word.append(m-1);R=len(word)
    assert R==k**(m-2)+1 and word.count(m-1)==1
    assert all(a!=b for a,b in zip(word,word[1:]))
    for start in range(R):
        colors=set()
        for end in range(start,R):
            colors.add(word[end])
            assert end-start+1<=lam**(len(colors)-1)
    size=R+1
    matrix=[[int(j==i+1 and word[i]==m-1) for j in range(size)]
            for i in range(R)]+[[0]*size]
    # Generator D_a has a 1 on edge (i,i+1) exactly when word[i]=a.
    # Compute D_a M - M D_a as a full integer matrix.
    for a in reversed(word[:-1]):
        new=[[0]*size for _ in range(size)]
        for i in range(size):
            for j in range(size):
                if i<R and word[i]==a:new[i][j]+=matrix[i+1][j]
                if j>0 and word[j-1]==a:new[i][j]-=matrix[i][j-1]
        matrix=new
    assert matrix[0][R]==1
    assert sum(abs(matrix[i][j]) for i in range(size) for j in range(size))==1
    signed=[(m-1,1)]
    for a in reversed(word[:-1]):
        signed=[(a,1)]+signed+[(a,-1)]+[(b,-s) for b,s in reversed(signed)]
    primes=[2,3,5] if R<=10 else [2]
    for p in primes:
        counts=[1]+[0]*R
        for a,sign in signed:
            for _ in range(1 if sign==1 else p-1):
                for j in range(R,0,-1):
                    if word[j-1]==a:counts[j]=(counts[j]+counts[j-1])%p
        assert counts[R]==1
    return dict(m=m,Lambda=lam,R=R,coefficient=matrix[0][R],word=tuple(word))

if __name__=='__main__':
    print(json.dumps([check(*case) for case in CASES],sort_keys=True))
    print('NILPOTENCE_MATRICES_OK')

