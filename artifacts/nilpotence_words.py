"""Construct test paths and expand their nested Lie commutators over integers."""
from functools import lru_cache
import json

CASES=((2,12),(3,3),(3,18),(4,3),(4,4))

@lru_cache(None)
def endpoint(colors,a,lam):
    if len(colors)==1:return (a,)
    b=min(x for x in colors if x!=a)
    left=endpoint(tuple(x for x in colors if x!=b),a,lam)
    right=endpoint(tuple(x for x in colors if x!=a),b,lam)
    k=lam if lam%2 else lam-1
    pieces=[left if i%2==0 else right for i in range(k)]
    for old,new in zip(pieces,pieces[1:]):
        assert old[-1] not in new and new[0] not in old
    word=sum(pieces,())
    assert word[0]==word[-1]==a and set(word)==set(colors)
    assert len(word)==k**(len(colors)-1)
    return word

def check(m,lam):
    prefix=endpoint(tuple(range(m-1)),0,lam);last=m-1
    assert last not in prefix and prefix[-1]!=last
    word=prefix+(last,)
    polynomial={(last,):1}
    for letter in reversed(prefix):
        new={}
        for old,c in polynomial.items():
            a=(letter,)+old;b=old+(letter,)
            new[a]=new.get(a,0)+c;new[b]=new.get(b,0)-c
        polynomial={w:c for w,c in new.items() if c}
    assert polynomial[word]==1
    assert all(len(w)==len(word) for w in polynomial)
    return dict(m=m,Lambda=lam,R=len(word),coefficient=polynomial[word],
                terms=len(polynomial),word=word)

if __name__=='__main__':
    print(json.dumps([check(*case) for case in CASES],sort_keys=True))
    print('NILPOTENCE_WORDS_OK')
