---
kind: evidence
---

```python
"""Extract two independent exact face-class certificates from archived files."""
from pathlib import Path
import json,subprocess,sys,tempfile

def main():
 root=Path('artifacts');results=[]
 with tempfile.TemporaryDirectory() as tmp:
  for name in ('coatom_faces.py','coatom_graphs.py'):
   page=root/(name+'.md');code=page.read_text().split('```python\n')[1].split('\n```')[0]
   path=Path(tmp)/name;path.write_text(code)
   run=subprocess.run([sys.executable,str(path)],text=True,capture_output=True,check=True,timeout=30)
   results.append(json.loads(run.stdout))
 assert results[0]==results[1]
 assert [(r['concepts'],r['VC'],r['LD'],r['faces'],r['coatoms'],r['covers']) for r in results[0]]==[(4,2,2,10,4,16),(16,2,3,66,16,160)]
 print(json.dumps(results,sort_keys=True));print('COATOM_COMPRESSION_CHECKS_PASS')
if __name__=='__main__':main()

```
