"""Only the newly extracted arithmetic function is run against two synthetic integer lists."""
import ast,hashlib,difflib
from pathlib import Path
p=Path(__file__).resolve().parent
def get(k,h):
    b=(p/k).read_bytes()
    check(k,h,hashlib.sha256(b).hexdigest())
    return b.decode()
def check(k,t,x):
    print(k,'expected',t,'observed',x,file=o,flush=True)
    if t!=x:raise SystemExit(2)
with (p/'records/slots_r3.txt').open('x',encoding='utf8',newline='\n') as o:
    old=get('identity_live.py','5e3d03c1cb6361bb675eacd41f589eef570d9e28af7ee514e26c091e0b25e666')
    new=get('identity_live_r3.py','cab9fe05e161a3fecf8ec07a36cf94eaedef8c2307c1d0eba6eefed257754e21')
    o.writelines(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'original pre-send','r3',n=1))
    funcs=[x for x in ast.parse(new).body if isinstance(x,ast.FunctionDef) and x.name=='free_number']
    check('selector',1,len(funcs))
    m={}
    exec(compile(ast.Module(body=funcs,type_ignores=[]),'<selector>','exec'),m)
    check('noncontinuous but free',(4,True,False),m['free_number']([1,3,7]))
    check('one change on either machine occupies number',(4,False,False),m['free_number']([1,3,4]))
    print('SYNTHETIC PASS',file=o)
