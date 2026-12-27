"""Independent ternary-state enumeration of every nested pair B subset A."""
from itertools import product
from fractions import Fraction
import json

def run(d,q):
    grid=list(product(range(q),repeat=d));n=len(grid)
    def get(indices):
        coords=[];occupied=0
        for i in range(d):
            coords.append(len(set(grid[x][i] for x in indices)))
            occupied+=len(set(tuple(grid[x][j] for j in range(d) if j!=i) for x in indices))
        volume=1
        for t in coords:volume*=t
        return Fraction(len(indices),occupied),coords,volume
    removals=0
    for pattern in product((0,1),repeat=n):
        A=[i for i,b in enumerate(pattern) if b]
        if not A:continue
        ra,na,va=get(A)
        assert all(ra<=x for x in na)
        for i in range(d):
            for fixed in product(range(q),repeat=d-1):
                U=[j for j in A if tuple(grid[j][h] for h in range(d) if h!=i)==fixed]
                if 0<len(U)<ra:
                    after=[j for j in A if j not in U]
                    assert after and get(after)[0]>ra
                    removals+=1
    restrictions=0
    for states in product((0,1,2),repeat=n):
        A=[i for i,s in enumerate(states) if s]
        B=[i for i,s in enumerate(states) if s==2]
        if not B:continue
        ra,na,va=get(A);rb,nb,vb=get(B)
        if any(Fraction(nb[i],na[i])**(48*d)<=Fraction(1,max(na)) for i in range(d)):
            assert Fraction(vb,va)**(48*d*d)<=Fraction(1,va)
            restrictions+=1
    return dict(m=d,p=q,subsets=2**n-1,removals=removals,restrictions=restrictions)

if __name__=='__main__':
    print(json.dumps([run(2,2),run(2,3),run(3,2)],sort_keys=True))
    print('CORE_INDEPENDENT_OK')

