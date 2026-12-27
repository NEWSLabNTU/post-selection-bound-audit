"""Additional scheduling path only. PC synthetic host in memory."""
import sys,time,os,json
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace as NS
w=Path(__file__).resolve().parent
sys.path.insert(0,str(w))
if os.name=='nt':
 sys.modules['resource']=NS(RLIMIT_NOFILE=1,getrlimit=lambda k:(1024,1024))
 sys.modules['pwd']=NS()
import dispatch30 as d,sharing30 as m,outer30 as o
from bound import enc,sha
files=d.package()
pkg=sha(enc({n:sha(b) for n,b in files.items()}))
docs={k:(d.mt/n).read_bytes() for k,n in [('request','DECISION_07B.md'),('owner','OWNER08P_r2.txt'),('handoff','DIAG07_HANDOFF.md')]}
docs['review']=b'synthetic'
def one(mode):
 pred=mode!='pair'
 seed=20261007 if pred else 20261006
 tag='p07' if pred else 'c06'
 role='predict' if pred else 'pair'
 train=m.ROOT
 path=train/(str(seed)+'_'+role)
 now=time.time_ns()
 end=now+300*10**9
 run='MT-CL1308-a02'
 req=dict(run=run,seed=seed,role=role)
 priority=dict(priority_proof=m.SCHEDULE,sharing=m.SHARING,mode='group_idle',gpu=o.GPU['06'][0],exclusive=False)
 grant=enc(dict(**req,expires_ns=end,source=m.CODE,priority_sha=sha(enc(priority))))
 start=enc(dict(request=req,grant=sha(enc(dict(request=req,release=sha(grant)))),admission=dict(priority=sha(enc(priority)))))
 v=dict(tag=tag,run=run,schedule=m.SCHEDULE,sharing=m.SHARING,package=pkg,k6_t1_clear=True,q6_priority_clear=True,
  cpu_io_ok=True,throughput_ok=True,continuous_window=True,q6_reserved=mode=='q6',predict_mib=4096,trace_mib=24000,
  training_bytes=8*m.G,trace_bytes=16*m.G,from_ns=now-10**9,until_ns=end,reserve_ns=60*10**9,start=sha(start),grant=sha(grant),
  budget_sha='a'*64,resource_sha='b'*64,pane=10,worker=11,tick=120)
 if mode=='expiry':v['from_ns']-=500*10**9;v['until_ns']=now-1
 _,src=d.make('06',docs,pkg,sha(enc(v)),v['from_ns'],v['until_ns'],v['reserve_ns'],enc(v))
 fs={o.D/n:b for n,b in src.items()}
 fs.update({train/(path.name+'.grant.json'):grant,path/'START.json':start,train/(str(seed)+'.GPU0.priority.json'):enc(priority)})
 if mode=='fault':fs[path/'HOLD.json']=b'{}'
 def read(p,h=None):
  b=fs[p]
  assert h is None or sha(b)==h
  return b
 def query(args,**kwargs):
  if 'compute-apps' in args[3]:
   return ('11, 1034' if pred else '')+('\n13, 22' if mode=='other' else '')
  free=27061 if mode=='lowgpu' else (27062 if pred else 32133)
  return o.GPU['06'][0]+', 610.57.04, '+str(free)+(', 95' if pred else ', 0')
 def locks(seed,slot,initial=False):m.stage(slot,initial)
 def publish(n,b):fs[o.D/n]=enc(b);return sha(enc(b))
 def execute(seed,token,check):
  assert sha(fs[o.D/'START'])==token
  check()
  return [dict(role=i) for i in range(3)]
 fake=NS(verify_previous=lambda seed:None,execute=execute)
 with patch.dict(sys.modules,session30=fake),patch.multiple(o,locks=locks,identity=lambda seed:None,read=read,
  publish=publish,credit30=lambda p:42*m.G,available30=lambda:76*m.G-int(mode=='lowram')),patch.multiple(m,read=read,live=lambda tag:(10,{11:121 if mode=='pid' else 120})),patch.object(os.path,'lexists',lambda p:p in fs),patch.object(os,'statvfs',lambda x:NS(f_favail=1000),create=True),patch.object(os,'getloadavg',lambda:[0],create=True),patch.object(os,'sched_getaffinity',lambda i:[1,2],create=True),patch.object(o.shutil,'disk_usage',lambda d:NS(free=4*m.G)),patch.object(o.subprocess,'check_output',query),patch.object(Path,'glob',lambda p,k:[w/n for n in files]),patch.object(os,'umask',lambda x:None),patch.object(time,'sleep',lambda x:None):
  ret=o.main('06',sha(src['order']))
 ok=mode in ('pair','predict')
 assert (ret==0)==ok and ((o.D/'START') in fs)==ok and ((o.D/'CLOSED') in fs)==ok and ((o.D/'HOLD') in fs)!=ok,mode
 print(mode,'admitted' if ok else 'before START stop')
for mode in ('predict','pair','lowgpu','lowram','fault','pid','other','expiry','q6'):one(mode)
print('package',pkg)

