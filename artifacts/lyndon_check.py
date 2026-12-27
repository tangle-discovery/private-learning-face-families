from pathlib import Path
import contextlib,io,json

def run(name):
 p=Path('artifacts')/(name+'.py')
 source=p.read_text()
 out=io.StringIO()
 with contextlib.redirect_stdout(out):exec(compile(source,str(p),'exec'),{'__name__':'__main__'})
 result=out.getvalue()
 return json.loads(result.splitlines()[0]),result
x,xout=run('lyndon_paths');y,yout=run('lyndon_matrices')
assert x==y and 'LYNDON_GROUP_WORDS_OK' in yout
v1a=json.loads(xout.splitlines()[2]);v1b=json.loads(yout.splitlines()[3]);assert v1a==v1b
assert [z['directions'] for z in v1a]==[2,8]
assert x['primitive_block_words']==65280 and x['lyndon_paths']==4080
assert x['matrix']==[[int(i==j) if i>=j else x['matrix'][i][j] for j in range(10)] for i in range(10)]
print(json.dumps({key:value for key,value in x.items() if key!='matrix'},sort_keys=True))
print(json.dumps([{k:v for k,v in z.items() if k!='words'} for z in v1a],sort_keys=True))
print('CENTRAL_DIMENSION_CHECKS_PASS')

