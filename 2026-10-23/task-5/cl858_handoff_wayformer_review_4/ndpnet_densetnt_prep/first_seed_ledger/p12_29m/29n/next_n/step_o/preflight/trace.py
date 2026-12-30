import sys,hashlib,ast
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[7]
N=D.parents[1]
seen={}
def hook(event,args):
    if event!='open' or not isinstance(args[0],str):return
    p=Path(args[0])
    if p.is_absolute() and T in p.parents and p.suffix=='.py':seen[p]=1
sys.addaudithook(hook)
sys.path.insert(0,str(N))
import start_n
eng=start_n.module()
o,link,ctx,fn=eng.s.load()
print('observed',ctx.name,'expected NDPNet')
assert ctx.name=='NDPNet'
modules={Path(x.__file__).resolve() for x in tuple(sys.modules.values()) if getattr(x,'__file__',None)}
for p in sorted(list(seen)):
    t=ast.parse(p.read_bytes())
    deferred=set()
    for f in ast.walk(t):
        if isinstance(f,ast.FunctionDef):
            for n in ast.walk(f):
                if isinstance(n,ast.Import):deferred.update(x.name for x in n.names)
                if isinstance(n,ast.ImportFrom):deferred.add(str(n.module))
    print('import' if p in modules else 'read',p.relative_to(T).as_posix(),','.join(sorted(deferred)))
print('r9 observed',sum(p.name=='r9_input.py' for p in seen),'expected 1')
assert sum(p.name=='r9_input.py' for p in seen)==1
print('controlled observed',sorted(p.stem for p in seen if p.stem in ('landing_pin','reference_n')),'expected landing_pin reference_n')
print('RESULT: PASS')
