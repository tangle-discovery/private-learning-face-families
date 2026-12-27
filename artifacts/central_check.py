"""Run the delivered central-quotient supplements from their archived files."""
from pathlib import Path
import json,subprocess,sys,tempfile

def main():
 root=Path('artifacts');results=[]
 with tempfile.TemporaryDirectory() as tmp:
  for name in ('central_linear.py','central_groups.py','central_semidirect.py'):
   page=root/name;code=page.read_text()
   p=Path(tmp)/name;p.write_text(code)
   run=subprocess.run([sys.executable,str(p)],capture_output=True,text=True,check=True,timeout=20)
   results.append(json.loads(run.stdout))
 assert results[1]==results[2]
 assert [r['group'] for r in results[1]]==[81,625]
 assert [r['quotient'] for r in results[1]]==[27,125]
 assert [r['bad'] for r in results[1]]==[53,521]
 assert [r['bad_sets'] for r in results[0]]==[7,63,36]
 print(json.dumps(results,sort_keys=True));print('CENTRAL_QUOTIENT_CHECKS_PASS')
if __name__=='__main__':main()

