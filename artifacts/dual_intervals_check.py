"""Compare independently constructed finite point/interval classes."""
from pathlib import Path
import types,json
root=Path('artifacts')
def module(name):
    p=root/(name+'.py');m=types.ModuleType(name)
    code=p.read_text()
    exec(compile(code,str(p),'exec'),m.__dict__)
    return m
a=module('dual_intervals');b=module('dual_intervals_independent')
data=[]
for N,k in [(4,1),(8,1),(8,2),(16,1),(16,2)]:
    first=a.solve(N,k);second=b.solve(N,k)
    for key in second:assert first[key]==second[key],(key,first,second)
    data.append(second)
print(json.dumps(data,sort_keys=True));print('DUAL_INTERVAL_CHECKS_PASS')
