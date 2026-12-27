"""Rerun every delivered finite supplement, from the repository root."""
import pathlib,types,json,math
from fractions import Fraction

ROOT=pathlib.Path('artifacts')


def module(name):
    p=ROOT/(name+'.py')
    code=p.read_text()
    mod=types.ModuleType(name)
    exec(compile(code,str(p),'exec'),mod.__dict__)
    return mod


a,b,d=map(module,['gq_pairs','gq_rref','decoder_check'])
first=[a.check(2),a.check(3)]
second=[b.verify(*b.doily()),b.verify(*b.rref_geometry(3))]
assert [{k:v for k,v in x.items() if k!='field'} for x in first]==second

# An explicit symplectic isomorphism for the doily representation at q=2.
points,lines=a.quadrangle(2)
duads=list(b.combinations(range(6),2))
basis=[{0,1},{1,2},{3,4},{4,5}]
mapping=[]
for v in points:
    S=set()
    for bit,E in zip(v,basis):
        if bit:S ^=E
    if len(S)==4:S=set(range(6))-S
    assert len(S)==2
    mapping.append(duads.index(tuple(sorted(S))))
assert len(set(mapping))==15
assert {frozenset(mapping[i] for i in L) for L in lines}==b.doily()[1]
assert set(a.quadrangle(3)[1])==b.rref_geometry(3)[1]

decoder=[d.check(n) for n in range(1,5)]
assert [x['families'] for x in decoder]==[1,4,44,1699]
assert decoder[-1]['hidden_survivor_cases']==135128

# Exact first power-extension counts, without materializing the universes.
extensions=[]
for q in (2,3):
    r=q+1;u=r*((r-1)**2+1)
    s=2+r**u+u*r**(u-1)+u*r**(u-r)
    extensions.append({'q':q,'u3':r**u,'s3':s})
assert extensions[0]=={'q':2,'u3':14348907,'s3':94065059}

# Finite sanity checks for the symbolic comparison inequalities.
for m in range(2,101):
    r0=(m+1)**4;q=1<<(r0-1).bit_length();r=q+1
    seed=2*r*((r-1)**2+1)+2
    assert r<=3*r0<=r0*r0
    assert seed<=56*r0**3
    assert 100*m*seed<=5600*r0**4<=r0**7
assert Fraction(5,4)*(Fraction(2,81)+Fraction(1,2))<Fraction(17,20)
assert Fraction(5,4)**10>4
assert math.exp((math.e-1)/8)<1.25

output={'seed_checks':first,'independent_checks':second,'decoder':decoder,
        'extension_counts':extensions,'doily_isomorphism':mapping}
expected=json.loads((ROOT/'expected.json').read_text())
assert output==expected, (output,expected)
print('ALL_COMPONENT_CHECKS_PASS')
print(json.dumps(output,sort_keys=True))

