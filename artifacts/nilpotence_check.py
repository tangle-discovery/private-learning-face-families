"""Rerun and compare both independent integer certificates."""
from pathlib import Path
import types,json
root=Path('artifacts')
def module(name):
    p=root/(name+'.py');m=types.ModuleType(name)
    code=p.read_text()
    exec(compile(code,str(p),'exec'),m.__dict__)
    return m
a=module('nilpotence_words');b=module('nilpotence_matrices')
assert a.CASES==b.CASES
out=[]
for case in a.CASES:
    first=a.check(*case);second=b.check(*case)
    for key in second:assert first[key]==second[key],(key,first,second)
    out.append({key:first[key] for key in ('m','Lambda','R','coefficient','terms')})
print(json.dumps(out,sort_keys=True));print('NILPOTENCE_CHECKS_PASS')
