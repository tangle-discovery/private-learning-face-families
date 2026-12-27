"""Compare complete product classes and their independent exact dimensions."""
from pathlib import Path
import types,json

def main():
    root=Path('artifacts');answers=[]
    for name in ['product_direct.py','product_patterns.py']:
        path=root/name;code=path.read_text()
        module=types.ModuleType(name)
        exec(compile(code,str(path),'exec'),module.__dict__)
        answers.append(module.main())
    assert answers[0]==answers[1]
    assert [(a['concepts'],a['VC'],a['LD']) for a in answers[0]]==[(16,4,4),(32,4,5)]
    print(json.dumps([{k:v for k,v in a.items() if k not in ('queries','rows')} for a in answers[0]],sort_keys=True))
    print('FULL_PRODUCT_DIMENSIONS_PASS')

if __name__=='__main__':main()

