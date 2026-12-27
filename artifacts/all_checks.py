"""Replay every independent finite certificate delivered in this run."""
from pathlib import Path
import subprocess,sys

CASES=(
 ('check_components.py','ALL_COMPONENT_CHECKS_PASS'),
 ('join_check.py','JOIN_CHECK_OK'),
 ('wreath_check.py','WREATH_CHECKS_PASS'),
 ('dual_intervals_check.py','DUAL_INTERVAL_CHECKS_PASS'),
 ('nilpotence_check.py','NILPOTENCE_CHECKS_PASS'),
 ('core_check.py','CORE_ALGEBRA_CHECKS_PASS'),
 ('lyndon_check.py','CENTRAL_DIMENSION_CHECKS_PASS'),
 ('retraction_check.py','RETRACTIBLE_GROUP_CHECKS_PASS'),
 ('chamber_check.py','CHAMBER_PROJECTION_CHECKS_PASS'),
 ('central_check.py','CENTRAL_QUOTIENT_CHECKS_PASS'),
 ('coatom_check.py','COATOM_COMPRESSION_CHECKS_PASS'),
 ('parallel_check.py','PARALLEL_KEY_ENTROPY_CHECKS_PASS'),
 ('product_check.py','FULL_PRODUCT_DIMENSIONS_PASS'),
)

def main():
 root=Path('artifacts')
 for name,expected in CASES:
  path=root/name
  if name=='coatom_check.py':
   path=root/(name+'.md');code=path.read_text().split('```python\n')[1].split('\n```')[0]
  else:
   code=path.read_text()
  run=subprocess.run([sys.executable,'-c',code],capture_output=True,text=True,timeout=90)
  if run.returncode or expected not in run.stdout:
   print(run.stdout);print(run.stderr,file=sys.stderr);raise AssertionError(name)
  print(name+': PASS',flush=True)
 print('KNOWLEDGE_RELEASE_CHECKS_PASS')
if __name__=='__main__':main()

