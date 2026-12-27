"""Portable offline acceptance. No SSH invocation or GPU. Test gate with real private, self-expiring child."""
from pathlib import Path
import sys,time,json,subprocess,hashlib,os,inspect,ast
import numpy as np
import compare41 as c
import start41 as s
Q=Path(__file__).resolve().parent
def chk(key,ok):
 print(key,'PASS' if ok else 'FAIL',flush=True)
 if not ok:raise ValueError(key)
def rejects(fn):
 try:fn()
 except (ValueError,RuntimeError):return True
 return False
def exercise():
 pins=json.loads((Q/'testpins41.json').read_bytes())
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
 packages=[x.split() for x in (Q.parents[2]/'cl131_post_seed2_tools/phase_b/ssh_log/7474_10.4.42.243/stdout.txt').read_text().splitlines() if x.startswith('PACKAGE ')]
 chk('X1 measured RECORD block',len(packages)==15 and all(x[2]==x[3] for x in packages) and sum(x[4]!=x[5] for x in packages)==12)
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
