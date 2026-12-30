"""Static read of named sources only. No imports of program modules."""
from pathlib import Path
import ast,hashlib
here=Path(__file__).resolve().parent
def read(p):
    raw=p.read_bytes()
    return raw.decode('utf8').splitlines(),hashlib.sha256(raw).hexdigest()
def check(label,x,y):
    print(label,'observed',x,'expected',y,flush=True)
    if x!=y: raise AssertionError(label)
def calls(src):
    return [ast.unparse(n.func) for n in ast.walk(ast.parse('\n'.join(src))) if isinstance(n,ast.Call)]
def show(src,a,b):
    for i in range(a,b+1): print(i,src[i-1])
old,h=read(here.parent/'verify29p.py')
check('original driver',h,'fb04606aa078bdafa89cd9d8cfd7ac6709ae791a2ca89c60a8453f6a69c99668')
lib,h=read(here.parent/'local29p.py')
check('implementation',h,'c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6')
new,h=read(here/'files_only.py')
check('file entry',h,'874f5d067be36e59c80b1f8577f8359de0f24ba69a40276013c3f6bfdc395d43')
position=new.index('def file_checks():')+1
check('original race block',new[position:position+10],old[151:161])
check('original file block',new[position+10:position+41],old[167:198])
block=calls(new)
check('excluded calls',[c for c in block if c.split('.')[-1] in
      ('run','transport','send','receive','Transfer','_connect','Client','Listener','accept','endpoint','Pipe','listen','Observed')],[])
check('independent calls',[block.count(x) for x in ('m.withdraw_first','m.archive_once')],[3,4])
for src,name in ((old,'race'),(lib,'exclusive'),(lib,'withdraw_first'),(lib,'archive_once')):
    fn=next(n for n in ast.parse('\n'.join(src)).body if isinstance(n,ast.FunctionDef) and n.name==name)
    print('direct calls',name,fn.lineno,fn.end_lineno,calls(src[fn.lineno-1:fn.end_lineno]))
for i,j in [(40,45),(65,69),(83,110),(147,152)]:show(lib,i,j)
for i,j in [(59,88),(101,115)]:show(old,i,j)
print('STATIC FILE SCOPE ONLY: CONFIRMED')
