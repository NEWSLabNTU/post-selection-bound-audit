"""PC-only proof of acceptance flow with the reviewed controller, ephemeral fake kernel and worker responses."""
from pathlib import Path
import sys,types,os,hashlib,json
from unittest.mock import patch
from types import SimpleNamespace as NS
from contextlib import contextmanager
w=Path(__file__).resolve().parent
app=w.parent/'review7/code'; cpu=w.parents[1]/'cl1309_mt_a02_bound/code'
sys.path[:0]=[str(app),str(cpu),str(app.parent)]
for n in ('fcntl','resource','h5py'):sys.modules[n]=types.ModuleType(n)
import site241 as s,controller as ctl,contract as c,bind_parent as bp,integrity,cpu_origin as orig
from cpu_origin import sha,pack,create
with patch.object(Path,'relative_to',lambda p,root: p.as_posix()[len(root.as_posix())+1:]):integrity.verify(app,bp.SOURCE)
R=w/sys.argv[1];R.mkdir()
B=29059829232
p=dict(k6_tick=31464776,boot='a11acd87-d3ec-4314-b818-3d5377592b66',credit_anon=True)
class PathSim:
 def __init__(self,v):self.n=v
 def __truediv__(self,z):return PathSim(z)
 def read_bytes(self):return b'() S '+b'0 '*18+b'31464776'
 def read_text(self):
  if self.n=='status':return stat
  return p['boot']
 def iterdir(self):return map(PathSim,range(N))
 def stat(self):return NS(st_uid=s.UID,st_size=9686609744,st_dev=2,st_ino=self.n,st_blocks=19200000)
N=3
ok='RssAnon: 4194304 kB\nVmRSS: 8388608 kB\nVmSwap: 0 kB\n'
with patch.object(s,'Path',PathSim),patch.object(os,'readlink',lambda f:'/memfd:k6-rows (deleted)'):
 for stat in (ok,ok.replace('0 kB','1 kB'),ok.replace('8388608','33554433'),ok.replace('4194304','8388609'),'',ok+ok):
  assert s.credit30(p)==(B+4*2**30 if stat==ok else 0)
 stat=ok
 assert s.credit30(dict(p,k6_tick=0))==0
 assert s.credit30(dict(p,credit_anon=False))==B
 N=2;assert s.credit30(p)==0
print('credit 9 branches OK')
p.update(from_ns=1,expires_ns=100,duration_ns=10,host_bytes=8*2**30,priority_clear=True,cpu_io_ok=True,mode='group_idle',exclusive=False,peak_mib=None,margin_mib=None)
for tm,ram,ok in [(1,102,True),(1,101,False),(90,102,False)]:
 assert s.room30(p,tm,32000,False,ram*2**30,0,0,94*2**30)==ok
print('capacity pass/low/expired OK')
ctl.ROOT=s.ROOT=R
ctl.socket.gethostname=lambda:s.HOST
os.getuid=os.geteuid=lambda:s.UID
ctl.local=s.local=lambda *a:None
orig.syncdir=ctl.syncdir=s.syncdir=lambda p:None
orig.os.O_DIRECTORY=orig.os.O_NOFOLLOW=0
ctl.fcntl.LOCK_EX=ctl.fcntl.LOCK_NB=0
ctl.fcntl.flock=lambda *a:None
proof={'synthetic':True}
origin=dict(ego=36854,roster=sha(b'synthetic'))
ctl.accepted_origin=s.accepted_origin=lambda *a:({'metadata':'synthetic'},origin,c.CLOSED)
ctl.bridge.project=lambda *a:proof
class FakeSite(s.Site):
 def origin_pins(self):return ()
 def bound_table_bytes(self):return c.tables(cpu)
 def existing_metadata_snapshot(self,*a):return {}
 def gpu0_released(self):
  self.admission={'synthetic':True}
  return True
 def pair_ready(self):return self.gpu0_released()
 def lease_current(self):return True
 def hp07_and_wfo_clear(self):return True
 def verify_binding_capacity_and_isolation(self,*a):return True
 def isolated_commands(self,req,d,grant,reader_only):
  for k in (('history','predict') if self.role=='predict' else ('pair',)):
   self.envelopes[k]=dict(request=req,role=k,grant=grant)
  return {k:d/k for k in self.envelopes}
 @contextmanager
 def resources(self,req):yield self
 def verify_runtime(self,req,d,grant):
  h=create(d/'runtime/live.json',pack(dict(request=req,grant=grant)))
  return create(d/'RUNTIME.json',pack(dict(live=h,grant=grant)))
def stand(path):
 d=path.parent
 t=json.loads((d/(path.name+'.json')).read_bytes())
 assert t['start_sha']==sha((d/'START.json').read_bytes())
 names=['predictions.private'] if path.name=='predict' else ['residuals.private','fit.private']
 files={n:create(d/'out'/n,b'synthetic') for n in names}
 create(d/'out/candidate.json',pack(dict(request=t['request'],grant=t['grant'],files=files)))
 return NS(wait=lambda:0)
ctl.connected=lambda h,p:[0,stand(p).wait()]
ctl.spawn=stand
seed=20261006;closed=None
real_open=os.open;real_close=os.close
p.update(seed=seed,run=bp.RUN,gpu=bp.GPU)
for role in ('predict','pair'):
 g=dict(role=role,seed=seed,run=s.RUN,host=s.HOST,owner=s.OWNER,recovery=s.REQUEST,science=s.SCIENCE,
 source=bp.SOURCE,origin=c.CLOSED,review='PASS',start=c.START,expires_ns=2**62,free_bytes=1,memory_bytes=1,priority_sha=sha(pack(p)),
 prediction_close=closed,model=(dict(uuid=c.GPU,pyvenv_sha256=bp.VENV) if role=='predict' else None))
 for n in ('review_sha','review_receipt','immutable','isolation','capacity','heading'):g[n]=sha(b'synthetic')
 h=create(R/(str(seed)+'_'+role+'.grant.json'),pack(g))
 args=bp.arguments(seed,role,bp.SOURCE,h,pack(g),priority_bytes=pack(p) if role=='predict' else None,accepted_prediction_close=closed)
 site=FakeSite(*args)
 with patch.object(os,'open',lambda *a:7),patch.object(os,'close',lambda fd:None):
  closed=ctl.run_one(site,seed,role)
 assert closed==sha((site.stage/'CLOSED.json').read_bytes())
 print('synthetic',role,'arguments -> Site -> run_one -> START -> EXIT -> CLOSED OK')
