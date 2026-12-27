"""Replay both finite partition certificates from the delivered pages."""
from pathlib import Path
import types,json

def main():
    root=Path('artifacts')
    answers=[]
    for name in ['parallel_words.py','parallel_grid.py']:
        path=root/name
        code=path.read_text()
        module=types.ModuleType(name)
        exec(compile(code,str(path),'exec'),module.__dict__)
        answers.append(module.main())
    assert answers[0]==answers[1]
    assert all('canonical_blocks' in item for item in answers[0])
    assert [(a['points'],a['coatoms'],a['blocks_per_class']) for a in answers[0]]==[(16,16,4),(81,36,9)]
    summaries=[{k:v for k,v in a.items() if k!='canonical_blocks'} for a in answers[0]]
    print(json.dumps(summaries,sort_keys=True))
    print('PARALLEL_KEY_ENTROPY_CHECKS_PASS')

if __name__=='__main__':main()

