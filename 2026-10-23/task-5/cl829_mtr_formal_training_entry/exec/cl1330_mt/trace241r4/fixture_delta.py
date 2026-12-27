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
 final=mode.startswith('returned')
 pred=not mode.startswith('pair')
 seed=20261008 if pred else 20261007
 tag='p08' if pred else 'c07'
 role='predict' if pred else 'pair'
 train=m.ROOT
 path=train/(str(seed)+'_'+role)
 now=time.time_ns()
 end=now+300*10**9
 run='MT-CL1308-a02'
 req=dict(run=run,seed=seed,role=role,ego=36854,cut_atol=0,value_atol=0)
 priority=dict(priority_proof=m.SCHEDULE,sharing=m.SHARING,mode='group_idle',gpu=o.GPU['06'][0],exclusive=False)
 grant=enc(dict(**req,expires_ns=end,source=m.CODE,priority_sha=sha(enc(priority))))
 start=enc(dict(request=req,grant=sha(enc(dict(request=req,release=sha(grant)))),admission=dict(priority=sha(enc(priority)))))
 v=dict(tag=tag,run=run,schedule=m.SCHEDULE,sharing=m.SHARING,package=pkg,k6_t1_clear=True,q6_priority_clear=True,
  cpu_io_ok=True,throughput_ok=True,continuous_window=True,q6_reserved=mode=='q6',predict_mib=4096 if pred else 0,trace_mib=12288,stage_serial=True,upper_bound=False,
  sample_sha="8a55322ba2474842c2bfdd894bcdbf2559602e12ab06fc4217541bd79cb75c16",sample_mib=6710,margin_mib=5578,
  training_bytes=8*m.G,trace_bytes=16*m.G,from_ns=now-10**9,until_ns=end,reserve_ns=60*10**9,start=sha(start),grant=sha(grant),
  budget_sha='a'*64,resource_sha='b'*64,pane=10,worker=11,tick=120)
 v.update(other_unfunded_bytes=0,leaves=[[11,120]] if pred else [])
 if mode in ('released','k6alive','future','returned_both'):
  v.update(k6_return=dict(decision='RETURNED',boot=m.BOOT,pid=3654495,tick=31464776,released_bytes=94*m.G,
            terminal_sha='c'*64,release_sha='d'*64,t1_reconciled=True))
 if mode=='future':v.update(other_unfunded_bytes=1)
 if final:
  e=enc(dict(start=sha(start),codes=[0]))
  closed=enc(dict(exit_sha256=sha(e)))
  v.update(training_bytes=0,training_returned=True,predict_mib=0,training_closed=sha(closed))
 if mode=='pair_double':v.update(predict_mib=4096)
 if mode=='upper':v.update(upper_bound=True)
 if mode=='serial':v.update(stage_serial=False)
 if mode=='expiry':v['from_ns']-=500*10**9;v['until_ns']=now-1
 _,src=d.make('06',docs,pkg,sha(enc(v)),v['from_ns'],v['until_ns'],v['reserve_ns'],enc(v))
 fs={o.D/n:b for n,b in src.items()}
 fs.update({train/(path.name+'.grant.json'):grant,path/'START.json':start,train/(str(seed)+'.GPU0.priority.json'):enc(priority)})
 if final:
  for prev in ('p06','c06','p07','c07','p08'):
   p=train/('202610'+prev[1:]+('_predict' if prev.startswith('p') else '_pair'))
   fs[train/(p.name+'.grant.json')]=b'prior';fs[train/(prev+'.exit')]=b'0\n'
   fs[p/'CLOSED.json']=b'prior'
  fs[train/'c08.exit']=b'0\n'
  fs[path/'EXIT.json']=e
  fs[path/'CLOSED.json']=closed
  fs[train/'c08.receipt']=b'header\nBEGIN\nCLOSED '+sha(closed).encode()+b'\n'
  if mode=='returned_bad':fs[train/'c08.exit']=b'1\n'
 if mode=='fault':fs[path/'HOLD.json']=b'{}'
 def read(p,h=None):
  b=fs[p]
  assert h is None or sha(b)==h
  return b
 def query(args,**kwargs):
  if args[0]=='/usr/bin/vmstat':
   return 'header\nid wa si so bi bo\n99 0 0 0 0 0\n'+(('8' if mode=='cpu' else '12')+' 1 0 '+('1' if mode=='swap' else '0')+' 100 200\n')*3
  if 'compute-apps' in args[3]:
   assert pred
   return '13, 12288' if mode=='missing' else '11, 1034\n13, 12288'
  free=(15350 if pred else 12288)-int(mode in ('lowgpu','pair_low'))
  return o.GPU['06'][0]+', 610.57.04, '+str(free)+', 99'
 def locks(seed,slot,initial=False):m.stage(slot,initial)
 def publish(n,b):fs[o.D/n]=enc(b);return sha(enc(b))
 def execute(seed,token,check):
  assert sha(fs[o.D/'START'])==token
  check()
  return [dict(role=i) for i in range(3)]
 fake=NS(verify_previous=lambda seed:None,execute=execute)
 def exists(p):
  if str(p).replace('\\','/')=='/proc/3654495':
   if mode=='k6alive':return NS()
   raise FileNotFoundError()
  raise ValueError('unexpected')
 def resident(i,tick):
  if mode=='opaque':raise OSError()
  return m.conservative(3*m.G,0,3*m.G,2*m.G)
 ram=(16 if mode=='returned_both' else 68 if final else 23 if 'k6_return' in v else 75 if pred else 76)*m.G-int(mode=='lowram')
 with patch.object(Path,'stat',exists),patch.object(Path,'is_file',lambda p:p in fs),patch.object(Path,'read_text',lambda p:m.BOOT),patch.multiple(m,effective_cpu=lambda:24,leaf_bytes=resident),patch.dict(sys.modules,session30=fake),patch.multiple(o,locks=locks,identity=lambda seed:None,read=read,
  publish=publish,credit30=lambda p:42*m.G,available30=lambda:ram),patch.multiple(m,read=read,live=lambda tag:(10,{11:121 if mode=='pid' else 120})),patch.object(os.path,'lexists',lambda p:p in fs),patch.object(os,'statvfs',lambda x:NS(f_favail=1000),create=True),patch.object(os,'getloadavg',lambda:[100],create=True),patch.object(os,'sched_getaffinity',lambda i:[1,2],create=True),patch.object(o.shutil,'disk_usage',lambda d:NS(free=4*m.G)),patch.object(o.subprocess,'check_output',query),patch.object(Path,'glob',lambda p,k:[w/n for n in files]),patch.object(os,'umask',lambda x:None),patch.object(time,'sleep',lambda x:None):
  ret=o.main('06',sha(src['order']))
 ok=mode in ('pair','predict')
 assert (ret==0)==ok and ((o.D/'START') in fs)==ok and ((o.D/'CLOSED') in fs)==ok and ((o.D/'HOLD') in fs)!=ok,mode
 if ok:
  facts=json.loads(fs[o.D/'START'])['facts']
  assert len(facts)==2 and all(r['required']==ram and r['training_credit']==(m.G if pred else 0) for r in facts)
 print(mode,'admitted' if ok else 'before START stop')
for mode in ('pair','predict','pair_low','lowgpu','pair_double','upper','serial','missing','pid','lowram'):one(mode)
print('package',pkg)
