"""Portable offline acceptance. No SSH invocation or GPU. Test gate with real private, self-expiring child."""
from pathlib import Path
import sys,time,json,subprocess,hashlib,os,inspect,ast
import numpy as np
import wait60 as w60
import compare60 as c
import start60 as s
Q=Path(__file__).resolve().parent
def chk(key,ok):
 print(key,'expected True observed',bool(ok),'PASS' if ok else 'FAIL',flush=True)
 if not ok:raise ValueError(key)
def rejects(fn):
 try:fn()
 except (ValueError,RuntimeError):return True
 return False
def exercise():
 pins={"compare60.py":"ab312f8b4cce1edc860b9bf7eb3fb4b3c1a48c9e4f2776bc992cb5d25acea55d","start60.py":"558101e867e65f92e11eeb4e6673cb976d9242a8433a69460e4bcf90eb621053","wait60.py":"0282b22ba2c60c184f46d3e81ff506406ca1a6c94b709faf68c44dad796b5997"}
 for p,h in pins.items():chk(p,hashlib.sha256((Q/p).read_bytes()).hexdigest()==h)
 # Offline fixtures are confined to the package, using frozen metadata and synthetic predictions only.
 rows=c.csv.DictReader((Q.parent/'cl1116_xhost/STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv').open(),delimiter='\t')
 from zipfile import ZipFile
 with ZipFile(Q/'inputs41/cache0000.zip') as z:
  index=z.read('INDEX.json');chk('index',c.sha(index)==c.CACHE)
  ind=json.loads(index)['windows']
 ss=json.loads(c.read(Q/'subset41.json',c.SUB))
 refs=json.loads(c.read(Q/'refs41.json',c.REF))
 for r in rows:
  seed=r['seed']
  for suffix,h in [('json',c.LAUNCH[seed]),('ckpt',r['checkpoint_sha256'])]:
   p=Q/'inputs41'/(seed+'.'+suffix)
   c.read(p,h)
   chk('X1 '+seed+suffix,rejects(lambda:c.read(p,'0'*64)))
   if suffix=='json':
    bad=json.loads(p.read_bytes())
    bad['fields']['seed']['value']+=1
    chk('X1 changed field',c.sha(c.canon(bad))!=h)
  chk('X1 swapped '+seed,rejects(lambda:c.read(Q/'inputs41'/('20261007.ckpt' if seed=='20261006' else '20261006.ckpt'),r['checkpoint_sha256'])))
 packages=list(c.csv.DictReader((Q/'RECORD41.tsv').open(),delimiter='\t'))
 chk('X1 measured',len(packages)==15 and sum(x['matches']=='False' for x in packages)==12)
 ix=c.frozen(ind)
 def selection(x):
  return x['indices']==ix and x['seeds']==[20261006,20261007,20261008] and x['windows']==[ind[i]['window_id'] for i in ix]
 chk('X2',selection(ss) and not selection(dict(ss,indices=ix[1:])) and max(sum(y is not None for y in ind[i]['slot_ids']) for i in ix)==32 and any(refs['20261006'][i][1]%128 for i in ix))
 def packing(b,ids):
  return c.packing(b,ids,refs)
 ids=[r['window_id'] for r in ind]
 chk('X3',packing(ss['batch'],ids) and not packing(127,ids) and not packing(128,ids[::-1]))
 a=(np.zeros((3,6,60,5),'f4'),np.full((3,6),1/6,'f4'),np.zeros(3,'i2'))
 a[0][1,0,0,0]=1
 chk('X4 same',c.diffs(a,a)==[0,0,0,0])
 chk('X4 swap',c.diffs(a,tuple(x[[1,0,2]] for x in a))==[2,1,0,0])
 for j in range(3):
  b=tuple(x.copy() for x in a)
  b[j].view('u1').flat[0]^=1
  chk('X4 bit '+str(j),c.diffs(a,b)[0]==1 and c.hashes(a)!=c.hashes(b))
 b=tuple(x.copy() for x in a);b[0][0,0,0,4]=-0.0
 chk('Y1 signed zero',c.diffs(a,b)==[1,0,0,0])
 seq=s.jobs(c.LAUNCH)
 def complete(z):return z==[(seed,p) for p in ['A','B','full'] for seed in c.LAUNCH] and len(set(z))==9
 chk('X5 Y1',complete(seq) and not complete(seq[:3]+seq[4:]) and 'subprocess.run(' in inspect.getsource(s.main))
 base=c.R
 try:
  c.R=Q
  chk('X6',c.safe(Q/'subset41.json')==Q/'subset41.json' and rejects(lambda:c.safe(Q/'labels'/'blocked')) and rejects(lambda:c.safe(Q/'cache'/'..'/'sealed')))
 finally:c.R=base
 d={i:[0,0,0,0] for i in range(2915)}
 d[0]=[1,2,1,.3]
 out=c.summary(d,list(range(2915)))
 d.pop(2914)
 chk('Y2',not out['bit_equal'] and rejects(lambda:c.summary(d,list(range(2915)))))
 bad=dict(out,path='labels')
 chk('Y3',c.schema(out) and not c.schema(bad) and out['window_quantiles']['100']['max_abs_xy_m']==2)
 good=dict(free=28668,space=s.DISK,busy=False)
 def pair(u,v):
  it=iter([u,v]);return s.gate(lambda:next(it),lambda n:None,lambda:'RUN')
 chk('Y4',pair(good,good)=='RUN' and all(pair(good,x)==pair(x,good)=='WAIT' for x in [dict(good,free=28667),dict(good,space=0),dict(good,busy=True)]) and s.busy(['1015678 anything']) and not s.busy(['123 otheraccount']))
 def retired(text):return '10.2.15.118' not in text
 chk('Y5 withdrawn',all(retired((Q/n).read_text()) for n in pins if n.endswith('.py')) and not retired('10.2.15.118'))
 chk('pin chain',s.EXPECTED==pins['compare60.py'] and all(h in inspect.getsource(w60.main) for k,h in pins.items() if k!='wait60.py'))
 raw=c.read(Q/'decision60.json','65545b831c306ddb5647d0b94a8d78e2194ca31908f6920d32129b05c10b866d')
 v=json.loads(raw)
 print('observed identity',v['state'],c.state(v),'physical differences',len(v['changed']),'unresolved',len(v['unknown']))
 chk('V2 blocks full',c.state(v)=='private_required' and not c.permit(c.state(v),'full') and c.permit(c.state(v),'A'))
 chk('pending',c.decision(Q,'pending')=='pending' and c.permit('pending','B') and not c.permit('pending','full'))
 chk('tamper',rejects(lambda:c.decision(Q,'f'*64)) and rejects(lambda:c.state(dict(v,snapshot='0'*64))))
 u=dict(v,state='identical',changed=[],unknown=[])
 chk('identity cases',c.state(u)=='identical' and c.state(dict(u,unknown=['file']))=='incomplete' and c.state(dict(u,state='unestablished',late=['file']))=='unestablished')
 chk('split',s.jobs(c.LAUNCH,'subset')==seq[:6] and s.jobs(c.LAUNCH,'full')==seq[6:])
 short=c.summary({i:[0,0,0,0] for i in ix},ix)
 report={(phase,k):({'reference':short} if phase=='A' else {'reference':short,'same_host':short}) for k,phase in seq[:6]}
 chk('both passes',c.subset_ok(report) and rejects(lambda:c.subset_ok(dict(list(report.items())[:-1]))))
 report['B','20261008']['same_host']=c.summary({i:[int(i==0),0,0,0] for i in ix},ix)
 chk('one bit on B',not c.subset_ok(report))
 full={k:dict(windows=2915,differing_windows=0,missing_requested=0,bit_equal=True,capped=False) for k in refs}
 chk('share gate',c.share('identical',True,full) and c.share('unestablished',True,full) and not any(c.share(st,True,full) for st in ['incomplete','pending','private_required']) and not c.share('identical',False,full))
 full['20261006']['windows']-=1
 chk('one window missing',not c.share('unestablished',True,full))
 mismatch={k:list(range(2915)) for k in refs}
 todo,receipt=w60.plan(c,refs,ix,mismatch,False)
 print('sampled all-different scenario',receipt)
 chk('sample',len(todo)==12 and not receipt['capped'] and all(len(x)==32 and set(x).isdisjoint(ix) for x in receipt['sent'].values()))
 chk('sample order',receipt['sent']==w60.plan(c,refs,ix,mismatch,False)[1]['sent'] and rejects(lambda:c.selected('20261006',[31,31],ix,False)))
 todo,receipt=w60.plan(c,refs,ix,mismatch,True)
 print('clean subset all extra differ reserved',receipt['reserved'],'missing',receipt['missing'])
 chk('stop at cap',receipt['reserved']<=60_000_000_000 and receipt['capped'] and sum(receipt['missing'].values())>0)
 mismatch={k:[] for k in refs};mismatch['20261006']=[31]
 todo,receipt=w60.plan(c,refs,ix,mismatch,True)
 chk('single',len(todo)==1 and todo[0][1]==[31] and not receipt['capped'])
 bound=receipt['reserved']
 chk('one byte short',not w60.plan(c,refs,ix,mismatch,True,bound)[1]['capped'] and w60.plan(c,refs,ix,mismatch,True,bound-1)[1]['missing']['20261006']==1)
 # Exercise full-manifest aggregation using synthetic file reads, with no remote call.
 import unittest.mock as mock
 oldroot=c.R
 try:
  c.R=Q
  with mock.patch.object(c,'safe',side_effect=lambda p:p),mock.patch.object(c,'read') as read,mock.patch.object(c,'Path',c.Path):
   seed='20261006'
   manifest=[[i,x[4:],'unused'] for i,x in enumerate(refs[seed])]
   read.return_value=c.canon(manifest)
   with mock.patch.object(Path,'read_bytes',return_value=c.canon(dict(windows=2915,manifest='unused',mismatch=[]))):
    exact=c.finish(seed,ix,refs[seed],True,False,[])
    chk('full clean',exact['bit_equal'] and exact['statistics']['windows']==2915)
   manifest[31][1][0]='1'*64
   read.return_value=c.canon(manifest)
   with mock.patch.object(Path,'read_bytes',return_value=c.canon(dict(windows=2915,manifest='unused',mismatch=[31]))):
    cut=c.finish(seed,ix,refs[seed],True,True,[])
    chk('full cut',cut['missing_requested']==1 and cut['statistics'] is None and not cut['bit_equal'])
 finally:c.R=oldroot
 print('REHEARSAL local own child, no GPU, real 15-second interval, no signal',flush=True)
 p=subprocess.Popen([sys.executable,'-IBS','-c','import time;time.sleep(20)'])
 began=time.monotonic();starts=[]
 def fake():starts.append(p.poll());print('local sentinel only',starts,flush=True);return 'RUN'
 # Map only our specific child's live PID to the protected-process field; never spoof command names.
 def observe():
  live=p.poll() is None
  print('sample',round(time.monotonic()-began,3),'child',p.pid,'present',live,flush=True)
  return dict(good,busy=s.busy([str(p.pid)+" private"] if live else [],p.pid))
 chk('present',s.gate(observe,time.sleep,fake)=='WAIT' and not starts)
 chk('exit',p.wait()==0 and s.gate(observe,time.sleep,fake)=='RUN' and starts==[0])
 print('END OFFLINE')
if __name__=='__main__':exercise()
