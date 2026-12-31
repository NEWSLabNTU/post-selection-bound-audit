"""Source comparison only. No module loading or access to any private file or connection."""
from pathlib import Path
import sys,ast,hashlib,difflib
d=Path(__file__).resolve().parent
p=d.parent/'work/landing_o/step_p'
def eq(title,a,b):
    print(title,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(title)
def read(file,h):
    b=file.read_bytes()
    eq(file.name,hashlib.sha256(b).hexdigest(),h)
    return b
read(Path(__file__),sys.argv[1])
read(d/'PC_ADDENDUM_SCOPE.txt','71825f4ee1601822e5e06df52707a298e8367c06768fb8c1c8d7533e9c0fb9b7')
a=read(p/'port_31b.py','90be643626ad593bafdc05675b28c12d8dc653685675d8a85ceb82268f179b5e')
b=read(p/'port_31b_r2.py','c76e005bcadeb1dbfca500ea5e3614e53fea250da10645403db4d98e45a43a09')
eq('pc bytes',len(b),13981)
def parse(s):
    def key(n):
        if isinstance(n,ast.FunctionDef):return n.name
        if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name):return n.targets[0].id
        return ast.dump(n)
    return [(key(n),ast.dump(n)) for n in ast.parse(s).body]
left,right=parse(a),parse(b)
eq('same top level',[k for k,n in left]==[k for k,n in right],True)
eq('changes',[k for (k,n),(t,v) in zip(left,right,strict=True) if n!=v],['PAGE','ACK','slot','_annex','on_shift'])
for name in ['_prior','_prepare','_binding','_locked','_projection','for_private_review']:
    eq(name,dict(left)[name]==dict(right)[name],True)
for row in difflib.unified_diff(a.decode().splitlines(),b.decode().splitlines(),fromfile='port_31b.py',tofile='port_31b_r2.py',n=1):
    print(row)
print('No execution or new allocation.')
