"""Only inventory the ordinary software actually requested by the approved loader.
Do not create a copy, child, booking, grant or control file. Do not invoke a reader.
"""
from pathlib import Path
from hashlib import sha256
import sys
import os
import json
D=Path(__file__).resolve().parent
T=D.parents[3]
allowed=D.parent/'joint_n/fit_r3/basis.json'
def eq(k,v,w=True):
    print(k,'observed=',v,'expected=',w,flush=True)
    if v!=w: raise ValueError(k)
def allowed_source(p):
    return p.suffix=='.py' or p==allowed
eq('basis only',allowed_source(allowed))
eq('reject other json',allowed_source(allowed.with_name('other.json')),False)
eq('reject other extension',allowed_source(allowed.with_suffix('.bin')),False)
active=False
names={D/'launch_dense.py'}
def guard(event,args):
    if not active: return
    if event in ('subprocess.Popen','os.system','socket.connect','os.exec'):
        raise RuntimeError('external')
    if event!='open' or type(args[0]) is int: return
    p=Path(os.fsdecode(args[0])).absolute()
    # Runtime and standard library files are external dependencies, not part of T5 software.
    if T not in p.parents or Path(sys.prefix) in p.parents or Path(sys.base_prefix) in p.parents: return
    if p.parent.name=='__pycache__' and p.suffix=='.pyc': return
    if not allowed_source(p): raise RuntimeError('not-software')
    names.add(p)
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS',
            'NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[key]='1'
os.environ['CUDA_VISIBLE_DEVICES']=''
sys.addaudithook(guard)
active=True
sys.path.insert(0,str(D))
import launch_dense as e
b,m=e.load()
ctx,r,teacher=m.load_worker(m.engine())
active=False
eq('program identity',e.PROGRAM in names and e.PROGRAM==D/'launch_dense.py')
eq('isolation',sys.flags.isolated==1 and sys.dont_write_bytecode==1)
eq('minimal set',all(x in names for x in (
  e.B/'batch_n.py',e.M/'meter_r3.py',e.M/'basis.json',Path(r.__file__),
  Path(ctx.job.__file__),Path(ctx.job.f.__file__),Path(ctx.reader.__file__),Path(r.a.__file__),
  Path(sys.modules[teacher.__module__].__file__))))
eq('synthetic absent',all(p.name not in ('check.py','hand_r3.py','verify_batch.py','render_n.py') for p in names))
eq('entry signature',sha256(e.PROGRAM.read_bytes()).hexdigest(),'a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440')
def view():
    return [(p.relative_to(T).as_posix(),len(v),sha256(v).hexdigest())
        for p in sorted(names,key=lambda p:p.as_posix()) for v in [p.read_bytes()]]
rows=view()
eq('only relative software',all(allowed_source(p) and p.resolve()==p and p.is_file() and
    T in p.parents and '..' not in p.parts for p in names))
eq('unique',len({r[0].lower() for r in rows}),len(rows))
eq('bytes stable',rows==view())
eq('one manifest',sum(1 for p in names if p.suffix!='.py'),1)
print('selected files',len(rows),'bytes',sum(v for _,v,_ in rows),'directory count',
    len({d for p in names for d in p.parents if T in d.parents}))
for p,n,h in rows:
    print('S',p,n,h,sep='\t')
print('ORDINARY SOFTWARE ONLY. No staged copy, late runtime imports or executable authority.')
