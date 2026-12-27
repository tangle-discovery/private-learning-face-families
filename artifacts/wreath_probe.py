"""Exact small gallery classes of iterated regular cyclic wreath groups."""
from itertools import product,combinations
from functools import lru_cache
import sys,json,time,random


def probe(m,p,cap=500000):
    leaves=list(product(range(p),repeat=m));ids={x:i for i,x in enumerate(leaves)}
    gen=[]
    for j in range(m):
        row=[]
        for x in leaves:
            y=list(x)
            if not any(x[:j]):y[j]=(y[j]+1)%p
            row.append(ids[tuple(y)])
        gen.append(tuple(row))
    identity=tuple(range(len(leaves)));G=[identity];idx={identity:0};edges=[]
    for g in G:
        row=[]
        for a in gen:
            h=tuple(g[k] for k in a)
            if h not in idx:
                if len(G)>=cap:return {'m':m,'p':p,'status':'group-cap','seen':len(G)}
                idx[h]=len(G);G.append(h)
            row.append(idx[h])
        edges.append(row)
    layers=[]
    for omit in range(m):
        color=[-1]*len(G);num=0
        for x in range(len(G)):
            if color[x]>=0:continue
            Q=[x];color[x]=num
            for g in Q:
                for j in range(m):
                    h=edges[g][j]
                    if j!=omit and color[h]<0:color[h]=num;Q.append(h)
            num+=1
        layers.append((num,color))
    bottom=layers[0][0];reach=[1<<i for i in range(bottom)]
    for j in range(1,m):
        nxt=[0]*layers[j][0]
        for x in range(len(G)):nxt[layers[j][1][x]] |=reach[layers[j-1][1][x]]
        reach=nxt
    rows=sorted(set(sum(((column>>i)&1)<<j for j,column in enumerate(reach)) for i in range(bottom)))
    M=len(rows);N=len(reach)
    result={'m':m,'p':p,'G':len(G),'atoms':bottom,'tops':N,'C':M}
    rng=random.Random(20261220)
    depth=M.bit_length()-1
    if M==1<<depth:
        for attempt in range(1000):
            cols=tuple(rng.sample(range(N),depth)); witness={}
            for i,row in enumerate(rows):
                t=sum(((row>>col)&1)<<j for j,col in enumerate(cols))
                witness.setdefault(t,i)
            if len(witness)==M:
                return dict(result,status='exact',VC=depth,LD=depth,
                            query_columns=cols,trace_witness_rows=witness,
                            upper_certificate='distinct-target leaf count')
    # Search a refuting triple first. Its eight trace witnesses certify VC>=3.
    for cols in combinations(range(N),3):
        witness={}
        for i,row in enumerate(rows):
            t=sum(((row>>col)&1)<<j for j,col in enumerate(cols))
            witness.setdefault(t,i)
            if len(witness)==8:
                return dict(result,status='VC-at-least-3',query_columns=cols,trace_witness_rows=witness)
    result['VC']=0
    for d in (1,2):
        if any(len({sum(((row>>col)&1)<<j for j,col in enumerate(cols)) for row in rows})==1<<d for cols in combinations(range(N),d)):result['VC']=d
    columns=sorted(set(sum(((row>>j)&1)<<i for i,row in enumerate(rows)) for j in range(N)));full=(1<<M)-1
    @lru_cache(None)
    def can(S,d):
        if d==0:return bool(S)
        if S.bit_count()<1<<d:return False
        return any(a and b and can(a,d-1) and can(b,d-1) for a,b in ((S&c,S&(full^c)) for c in columns))
    ld=0
    while can(full,ld+1):ld+=1
    return dict(result,status='exact',LD=ld)


if __name__=='__main__':
    start=time.monotonic();r=probe(int(sys.argv[1]),int(sys.argv[2]));r['seconds']=round(time.monotonic()-start,3)
    print(json.dumps(r,sort_keys=True))
