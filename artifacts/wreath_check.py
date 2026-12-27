"""Rerun both delivered wreath enumerations from Markdown artifacts."""
import pathlib,types,json

root=pathlib.Path('artifacts')
def module(name):
    page=root/(name+'.py')
    code=page.read_text()
    result=types.ModuleType(name)
    exec(compile(code,str(page),'exec'),result.__dict__)
    return result

first=module('wreath_probe');second=module('wreath_independent')
expected=[(27,2,2),(8,3,3),(16,4,4)]
records=[]
for case,answer in zip(((2,3),(3,2),(4,2)),expected):
    a=first.probe(*case);b=second.solve(*case)
    assert a['status']=='exact'
    for key in ('m','p','G','atoms','tops','C','VC','LD'):
        assert a[key]==b[key],(case,key,a[key],b[key])
    assert tuple(a[key] for key in ('C','VC','LD'))==answer
    records.append({key:a[key] for key in ('m','p','G','C','VC','LD')})
print(json.dumps(records,sort_keys=True))
print('WREATH_CHECKS_PASS')
