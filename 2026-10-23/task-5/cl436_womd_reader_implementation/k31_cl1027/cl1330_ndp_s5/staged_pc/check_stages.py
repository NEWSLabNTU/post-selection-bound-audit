"""PC only. Exercise one fabricated small P0 through the staged E9 proxies."""
from pathlib import Path
from types import SimpleNamespace as NS
import os,sys,functools,time,hashlib,json
from io import BytesIO
for k in ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[k]='1'
os.environ['CUDA_VISIBLE_DEVICES']=''
d=Path(__file__).resolve().parent
z=d.parents[3]/'cl1330_keyan10/ndp/s5_staged/code'
raw=(z/'FILES.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='62b8c22ae5ab4e729c4d6a646cc5e9dfac7a2a595bec67c257ff90262e1877e8'
for name,digest in json.loads(raw).items():
    assert hashlib.sha256((z/name).read_bytes()).hexdigest()==digest
sys.path[:0]=[str(z),str(z/'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main')]
import lane,bridge,parent,main as M,adapter_r3 as B,source5 as S
from retained107 import engine,independent5 as O
import policies,numpy as np
policies.core.Config=functools.partial(policies.core.Config,threads=1)
assert M.code()==json.loads((z/'code.json').read_bytes())
# Reuse only the original in-memory fixture definitions, without the old host loader.
mini=d.parent/'retained107/mini.py'
src=mini.read_text('utf8')
exec(compile(src[src.index('from retained107.engine import'):],str(mini),'exec'))
assert len(ordered)==25 and all(db.checkpoint=='synthetic' for db,_ in dbs.values())
g=(1,'P0',0,0)
t=NS(context='local-fixture',worker_bytes=20*2**30,end_ns=time.time_ns()+3600*10**9,reserve_ns=0)
stop=NS(is_set=lambda:False)
state=dict(p=NS(pid=os.getpid()),cpu=0,serial=0,state='running')
plan=parent.stage_plan()[1]
events=[]
class Pipe:
    def send(self,m):
        parent.stage_in(state,m,t,1,plan)
        events.append(m[6:9])
    def recv(self):
        assert state['state']=='phase'
        state['state']='running'
        return (t.context,os.getpid(),1,state['serial'],True)
host=object.__new__(bridge.Domain)
host.j=1
marks=[]
host.bundle=NS(mark=lambda *args:marks.append(args))
host.stage=lane.Stages(t,1,0,os.getpid(),Pipe(),stop,lambda:1)
host.stage(None,'plants',None)
ser=engine.Series(M,B,ordered,dbs,eps=1e-6)
sources=[]
class Runtime(Fixture):
    def source_matches(self,p,s,y,k):
        assert y is self.targets[s] and p==self.pin
        sources.append(s)
        return super().source_matches(p,s,y,k)
    def mark(self,k,s):host.mark(self.group,k,s)
runtime=Runtime(g)
runtime.bound=NS(host=host)
calls=[]
class Main:
    def __getattr__(self,k):return getattr(M,k)
    def joint(self,name,products,parts):
        assert events[-1]==(g,'joint',None)
        assert name=='NDPNet' and tuple(parts)==S.SEEDS and all(p['binding']==runtime.pin for p in products)
        calls.append(name)
        return M.joint(name,products,parts)
gate=lane.Gate(engine,t,stop,0)
row=gate.one(Main(),B,runtime,runtime.cfg,ordered,dbs,ser.plants,g,ser.base,ser.evidence,1e-6)
assert tuple(events)==plan[:17] and state['serial']==17 and len(marks)==9
assert tuple(sources)==S.SEEDS and calls==['NDPNet'] and len(runtime.targets)==3
assert row['views']==6 and tuple(row['retained'])==S.SEEDS and row['table_check']['primary']['group']==g
assert all(ser.base[s,v].identity[:3]==(s,v,1) for s in S.SEEDS for v in engine.VIEWS)
print('PC fixture only: 25 windows, 1 P0, plants + 16 stages, 3 source identities, 9 marks, 1 joint, 6 views')
