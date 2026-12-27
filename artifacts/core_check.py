from pathlib import Path
import contextlib,io,json

def execute(name):
 p=Path('artifacts')/(name+'.py')
 code=p.read_text()
 out=io.StringIO()
 with contextlib.redirect_stdout(out):exec(compile(code,str(p),'exec'),{'__name__':'__main__'})
 return json.loads(out.getvalue().splitlines()[0])
a=execute('core_checks');b=execute('core_independent')
assert a==b
print(json.dumps(a,sort_keys=True))
print('CORE_ALGEBRA_CHECKS_PASS')

