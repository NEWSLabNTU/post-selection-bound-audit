"""Local only. Real bound modules. Windows substitutes for Linux, device, private inputs and model."""
from pathlib import Path,PurePosixPath as P
from types import SimpleNamespace as NS,ModuleType
from unittest.mock import patch
from contextlib import contextmanager
import os,sys,json,hashlib,io,numpy as np
w=Path(__file__).resolve().parent
app=w.parent/'review5/code'
cpu=w.parents[1]/'cl1309_mt_a02_bound/code'
sys.path[:0]=[str(app),str(cpu),str(app.parent)]
for n in ('fcntl','resource','h5py'):sys.modules[n]=ModuleType(n)
import site241 as s,controller as ctl,contract as c,roles,history,private_io as prv,parent241,train,origin241,bind_parent as bind,transfer,integrity
from cpu_origin import pack,sha
with patch.object(Path,'relative_to',lambda p,root: p.as_posix()[len(root.as_posix())+1:]):integrity.verify(app,bind.SOURCE)
data=c.tables(cpu)
pins,rows,_=origin241.tables(*data)
pin=pins[0]; seed=20261006
cfg=origin241.config((w.parents[1]/'handoff_20261206/recovery16/observed/6249/MTR_WOMD_S20261006_NAS.json').read_bytes(),pin,rows)
values={k:v['value'] for k,v in cfg['fields'].items()}
values['mtr']=cfg['mtr']
with patch.object(c,'Path',P),patch.object(roles,'Path',P):
 for key in ('BASE','SRC','PRED','ANCHOR','CLUSTER','ROOT'):setattr(c,key,P(getattr(c,key).as_posix()))
 roles.BASE=c.BASE;c.EXTRA=[Path(k).as_posix() for k in c.EXTRA]
 files=c.exact_model_files(pin,values)
 assert files==json.loads((w.parent/'files06.json').read_bytes())
 model=dict(files=files,uuid=c.GPU,sidecar=json.loads((w/'sidecars.json').read_bytes())[str(seed)],libraries=json.loads((w/'libraries.json').read_bytes()),pyvenv_sha256=bind.VENV)
 print('model files',len(files),'mounts', [len(c.mounts(role,pin,rows,model if role=='predict' else None)) for role in ('history','predict','pair')])
print('binding ok',bind.SOURCE)
keys=[(r['root_id'],'synthetic'+str(i),'ego') for i,r in enumerate(rows)]
roster=sha(pack(keys))
req=dict(run=bind.RUN,role='predict',seed=seed,origin=c.CLOSED,roster=roster,ego=len(keys),pin=sha(pack(pin)),source=sha(pack(ctl.original(pin))),start=c.START)
grant=sha(pack(req))
binding=dict(run=bind.RUN,seed=seed,grant=grant,origin=c.CLOSED,pin=req['pin'],ego=len(keys),roster=roster,sizes=c.SIZES)
att=NS(request=req,grant=grant,array_bytes=c.SIZES,check_namespace_and_grant=lambda st:st.seed==seed)
step1,step2=list(parent241.schedule(*data))[1]
shapes=[(32,21,39),(32,21),(32,21,3),(32,3),(768,20,29),(768,20),(768,3)]
item={k:np.zeros(shape,dtype=np.bool_ if k.endswith('_mask') else np.float32) for k,shape in zip(history.AG+history.MP,shapes)}
item.update(track_index_to_predict=0,center_objects_type=1,dataset_name='womd')
pipe=io.BytesIO()
class FakeIndex:
 count=len(keys)
 @contextmanager
 def ordered_keys(self,pin):yield iter(keys)
class FakeBroker(roles.Broker):
 def __init__(self,a,st,p):
  roles.Role.__init__(self,a,st,p)
  self.index=FakeIndex()
def stream(site,*args):
 for key in keys:
  site.identity_projection.__self__.used.add(key[0])
  yield key,item
with patch.object(history,'project_history',stream),patch.object(roles,'Broker',FakeBroker),patch.object(sys,'stdout',NS(buffer=pipe)):
 assert roles.dispatch(att,step1,pin,NS(train=train),data)==len(keys)
pipe.write(b'\x01');pipe.seek(0)
print('broker OK',len(keys),pipe.getbuffer().nbytes)
class FakeModel(roles.Model):
 def __init__(self,a,st,p):roles.Role.__init__(self,a,st,p)
 @contextmanager
 def training_model(self,pin,adapter):
  live=dict(pin,seed=seed,epoch=40,precision='highest',adapter_sha256=adapter)
  torch=NS(backends=NS(cuda=NS(matmul=NS(allow_tf32=False)),cudnn=NS(allow_tf32=False,benchmark=False)),are_deterministic_algorithms_enabled=lambda:True,get_float32_matmul_precision=lambda:'highest')
  yield NS(forward=lambda *a:dict(probs=np.full((1,64),1/64),traj=np.zeros((1,64,30,2)),kept_ids=np.arange(6)[None])),torch,live
out=w/sys.argv[1]
out.mkdir()
prv.OUT=out
with patch.object(roles,'Model',FakeModel),patch.object(sys,'stdin',NS(buffer=pipe)),patch.object(sys.modules['cpu_origin'],'syncdir',lambda p:None):
 receipt=roles.dispatch(att,step2,pin,NS(train=train),data)
assert sha((out/'candidate.json').read_bytes())==receipt
v=json.loads((out/'candidate.json').read_bytes())
assert v['files']=={'predictions.private':sha((out/'predictions.private').read_bytes())}
print('model stream, full projection, candidate OK',len(keys),'synthetic only')


