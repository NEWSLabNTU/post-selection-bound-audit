set -eu
/usr/bin/python3 -IBS - <<'PY'
import os,stat,socket,json,csv,io,hashlib,base64,collections,sys
from pathlib import Path
run='HP07-a04'
grant='694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6'
uid=1000090
base=Path('/home/thsxw/cl131/cl1005_multiobj/heldout/pair1303_a04')
root=base/run
sha=lambda x:hashlib.sha256(x).hexdigest()
wire=lambda a:(json.dumps(a,separators=(',',':'))+'\n').encode()
def need(v):
 if not v:raise ValueError()
def exists(p):
 try:s=p.lstat()
 except FileNotFoundError:return False
 need(s.st_uid==uid and stat.S_ISREG(s.st_mode))
 return True
def once(p,limit):
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC),'rb') as f:
  a=os.fstat(f.fileno())
  need(stat.S_ISREG(a.st_mode) and a.st_uid==uid and a.st_nlink==1 and 0<a.st_size<=limit)
  b=f.read(a.st_size+1)
  need(len(b)==a.st_size and a.st_ctime_ns==os.fstat(f.fileno()).st_ctime_ns and os.path.samestat(a,p.lstat()))
  return b
result={}
try:
 need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==uid)
 for p in (base,root):
  s=p.lstat()
  need(p.resolve(strict=True)==p and stat.S_ISDIR(s.st_mode) and s.st_uid==uid and stat.S_IMODE(s.st_mode)==0o700)
 plan=base64.b64decode('cnVuCXN0YXRlCXBoYXNlCWl0ZW0JbWVtYmVycwloaXN0b3JpY2FsX2JpbmRpbmdzCkhQMDctYTA0CU5PVF9TUEVOVAlICWF0dHJpYnV0ZXMJMQljNGFkZDViM2QxZWNmMjljZDk0ODUzYjc3ODY1ZDE1NGUxYTJiOGIxZDQ1MWFiOWQ0NDRmZDYwODllNmFhNDMwCkhQMDctYTA0CU5PVF9TUEVOVAlICWNhY2hlCTk2MzYJZWRjY2MyYjZiYTk1M2Q2ZTU3ZWZlZGNiMmM2MTFiNzE1NWRkNmFlOGQ5Njk4NmYzODI2OTRiNjJjZTVlZjhhOCs5MDhmMzM0MGNhNTVjYmRlZjI3ZGY3ZGM0YWRiNzY1OWRhZmZmZmEwYTc2NjdiY2I3Njg2MDRjMmYzNzhhZDg4CkhQMDctYTA0CU5PVF9TUEVOVAlICWNvbW1vbgkxCTkzZGMxMjQyYTdkNzFjMmFjMjk3YjJiNjljODIxNzkzNTU4OGJhZTA1YTA2MDEyNDhkODNmZWQ3NGJkM2Q1YzUKSFAwNy1hMDQJTk9UX1NQRU5UCUgJbGVkZ2VyXzIwMjYxMDA2CTQ4MTkJYzEzNzhmYzFlMTllNGQ2YWI5NGIyYzc2MDc5NWMzZmRhM2FlODVkMjhkYWRhMjVmZDFjOTEzMTQ4NTY0M2RmMSs1NjU5YmFkNTNmM2I0NzFjZDJmOTA4NzFmZDY2YTEzZDc0MDEyY2Y0YTBlYmM2M2VmYTI4MDIxMzg2ZmY1NGU2CkhQMDctYTA0CU5PVF9TUEVOVAlICWExXzIwMjYxMDA2CTEJMzQxNjBmODE4YjEyMjQ5N2U1ZjMxZWJiNzhkMGNmZWI1MmU4YTRhMjdiNWU0MTNkYzNhMjQ2ZWViYTZhYTRmNApIUDA3LWEwNAlOT1RfU1BFTlQJSAlmaXRfMjAyNjEwMDYJMQkyMjY1MDkzNmQwNzEwZDdiYmEwMjQ1M2Y5Y2ZjZjc5NTgzNDlkZjJmOTY4MzNhZWE0ZDhiNTJmMDA4OWU5MjY5CkhQMDctYTA0CU5PVF9TUEVOVAlICWNvbWJvXzIwMjYxMDA2CTEJNDRmNmQ1YzQ5ZGIyZDM3MGI1MTg0MTZmMDI5MDY0ZDEyNTIwY2UyNzg1ZjVkMTAzNjZlZjQ5YzZkOWViNmM0MwpIUDA3LWEwNAlOT1RfU1BFTlQJSAlsZWRnZXJfMjAyNjEwMDcJNDgxOQllZTA4NmExMTMwODg3NjljOGExNjNkY2NmYmUzN2E2NDljYmVhODI4YjYzYjQyODA0ZWU4NDM4OGU5M2FlZDE2K2FkYmFiNzRmYTFkMTEwZmQyOGEzOThlODViZTI5NmRiOGRlYzQwZTkzMzZlOGU4MjhiMWZkODM5NDcxYjdlNjgKSFAwNy1hMDQJTk9UX1NQRU5UCUgJYTFfMjAyNjEwMDcJMQkyM2ZiZmE1MDE0MjNjNzhiYzU4MTA4YjkzMjc1YjY1MDU5NWVlYjMyYTA1YjQ1MDI0NmJjZTY2NDJlNGUyMTkyCkhQMDctYTA0CU5PVF9TUEVOVAlICWZpdF8yMDI2MTAwNwkxCTQ5NDU5NDg2MzU1MTAyYTBjYzZhYmQ2MzBmMTNiYTdlYzc3N2YzNjdmNWI2MDI4Y2Y0Y2QyZGRiMmM1MmJjZjAKSFAwNy1hMDQJTk9UX1NQRU5UCUgJY29tYm9fMjAyNjEwMDcJMQllODZmNjA0MmNlNmNmNmU5NzM1YjhkODk4ZmRkM2UzM2RhNmU3OTc5OTY1N2EyOTRhNmE1YzhiNGExZDMxZmVjCkhQMDctYTA0CU5PVF9TUEVOVAlICWxlZGdlcl8yMDI2MTAwOAk0ODE5CTI4MTE1MzM4MjNmMTVmODk3ZjMxYzVkZGZhYWZjZjJjYTAxODNlNmM2NGJlM2NiM2EzNmVlZmE3YTA0ZmMwNWIrMTQ0Mzc5MzA1YjliMjMxMmYyNmFkYTU1NTEyYjhhYTllZWYwNmViY2E2MWJkYWM3MjhhYjgwMzg4OTIwNGE2YgpIUDA3LWEwNAlOT1RfU1BFTlQJSAlhMV8yMDI2MTAwOAkxCWEzYmFjNDYwMmIzZGIwOGFmZTcyZGVkOGJhMWMzNGE2NjU3ZTlmN2I1M2I1Y2VlNDIzZTg3YTk2NTI5NDUzNzEKSFAwNy1hMDQJTk9UX1NQRU5UCUgJZml0XzIwMjYxMDA4CTEJOTBlZjEyZjYxYWI2ZjgyNzNiMmRmNzY1NmIwOTc1MzAzYjY5ZjZhMDYwNzFkYzk3MWE4ZGE5MmNhYzBjODIxMgpIUDA3LWEwNAlOT1RfU1BFTlQJSAljb21ib18yMDI2MTAwOAkxCTUwNDBkNmU1NmJjZmVlMzhhOGUwNzllYWM4NjU4ZDg4Mzg3NmQwZTUxNjFlOTkyMjcxNTIxZjMzNGZmYWY1ZGQKSFAwNy1hMDQJTk9UX1NQRU5UCXBhaXIJd2VpZ2h0XzIwMjYxMDA2CTEJODRlNTFiY2QyNmJmZmRjZmRhYzMyM2NjNzMwNjE2Y2MzMGViYzZmOTI0YTg3MzVhMDU0YzEyM2I0ZDAzZmY3MApIUDA3LWEwNAlOT1RfU1BFTlQJcGFpcgl3ZWlnaHRfMjAyNjEwMDcJMQllNWZhZjAwN2QwNTYxYTc1OGE1NzY0NzBjYzM2ZjlhZWE0NDllNTQyY2E2ZmQyZTkzNmYxZWY4Yjg1NDk4NjQ1CkhQMDctYTA0CU5PVF9TUEVOVAlwYWlyCXdlaWdodF8yMDI2MTAwOAkxCTJmYzM0M2JlMmI1MGI1NGUxYWFjNTMxYWUyZjJhOWEzZjg2N2ViMmYzZjgzMTJlZDUzMTAwMGY2ZWUzOWQzODEK',validate=True)
 need(sha(plan)=='3d3ce464775b7bee378d3aa7ac4b241452411aad9d5feed42f421bd66751e848')
 rows=list(csv.DictReader(io.StringIO(plan.decode()),delimiter='\t'))
 need(len(rows)==18 and all(r['run']==run and r['state']=='NOT_SPENT' for r in rows))
 order=[]
 for r in rows:
  if r['phase']!='H' or r['item']=='common':continue
  for i in range(int(r['members'])):
   if r['item']=='cache' and i==2:order.append(('common',0))
   order.append((r['item'],i))
 need(len(order)==24104 and len(set(order))==24104 and len(set(x for x,i in order))==15)
 units={'actions.py': 220, 'cl1005_core.py': 199, 'cl1306_keyan10/auto/core/bounds.py': 52, 'cl1306_keyan10/auto/core/fields.py': 25, 'cl1306_keyan10/auto/core/identity.py': 43, 'cl1306_keyan10/auto/core/independent.py': 48, 'cl1306_keyan10/auto/core/interface.py': 80, 'cl1306_keyan10/auto/core/observe.py': 67, 'cl1306_keyan10/auto/core/pair.py': 160, 'cl1306_keyan10/auto/core/policy.py': 130, 'cl1306_keyan10/auto/core/reducer.py': 74, 'cl1306_keyan10/auto/core/resident.py': 40, 'cl1306_keyan10/auto/core/runner.py': 83, 'cl1306_keyan10/auto/core/scope29.py': 40, 'cl1306_keyan10/auto/core/spec.py': 4, 'cl1306_keyan10/auto/core/split29.py': 81, 'cl1306_keyan10/auto/core/transport.py': 59, 'cl1307_hp_combo/combo.py': 187, 'cl1307_hp_combo/origin_r5.py': 83, 'cl1307_hp_heldout/__init__.py': 1, 'cl1307_hp_heldout/parent_r2.py': 197, 'cl1307_hp_heldout/pins.py': 95, 'cl1307_hp_heldout/sources.py': 277, 'cl1307_hp_heldout/weights.py': 61, 'cl1307_keyan10/hp/controller.py': 175, 'cl1307_keyan10/hp/dispatch.py': 59, 'cl1307_keyan10/hp/join.py': 21, 'cl1307_keyan10/hp/ledger.py': 85, 'cl1307_keyan10/hp/receipt.py': 78, 'cl1307_keyan10/hp/workers.py': 198, 'cl131/__init__.py': 1, 'cl131/cache_build.py': 371, 'cl131/common.py': 168, 'cl131/ledger.py': 225, 'cl131/model_adapter.py': 116, 'cl131/native_rows.py': 175, 'cl131/semantics.py': 120, 'cl162/__init__.py': 0, 'cl162/features_v1.py': 447, 'cl240_core.py': 288, 'cl243_core.py': 92, 'cl244_core.py': 111, 'cl247_core.py': 193, 'cl248_core.py': 73, 'cl253_core.py': 212, 'cl259_core.py': 315, 'entry.py': 59, 'handoff.py': 128, 'ho_common.py': 216, 'ho_core.py': 260, 'hp07_fd.py': 265, 'load_heldout.py': 309, 'unknown': 0}
 waits={}
 for role in ('child1','child2','child3','parent'):
  for suffix in ('fault','wait'):
   k=role+'.'+suffix
   try:
    if not exists(root/k):continue
    b=once(root/k,512)
    a=json.loads(b)
    need(type(a)==list and wire(a)==b)
    if suffix=='fault':
     t,stage,code,line,category=a
     need(type(t)==type(line)==int and t>0 and 0<=line<=units[code] and (line==0)==(code=='unknown'))
     need(stage in 'dispatch worker projection combo fork cpu-receive cpu-projection cpu-check cpu-reply barrier cpu-close device model close'.split())
     need(category in 'MemoryError TimeoutError PermissionError FileNotFoundError ConnectionError OSError AssertionError AttributeError ImportError KeyError IndexError TypeError ValueError RuntimeError OverflowError ArithmeticError other'.split())
     result[k]=a
    else:
     phase,pid,status,t=a
     need(phase in ('terminal','setup-cleanup','stop-cleanup') and type(t)==type(pid)==type(status)==int and t>0 and pid>0 and 0<=status<=65535)
     waits[role]=pid
     result[k]=[phase,status,t,os.waitstatus_to_exitcode(status)]
   except BaseException:result[k]='invalid'
 result['plan']=sha(plan)
 receipts={}
 for k,p in [('first',root/'first.fd'),('stop',root/'stop'),('bound',base/(run+'.bound')),('exit',base/(run+'.exit'))]:
  b=once(p,4096)
  receipts[k]=json.loads(b)

 first,stop,bound,end=(receipts[k] for k in ('first','stop','bound','exit'))
 result['wrapper_rc']=int(end[3])
 need(first[:2]==[run,grant] and stop[:3]==[run,grant,'LOCK'] and bound[0]==end[0]==run)
 need(bound[2]<=first[3]<=stop[3]<=end[5] and first[2]==bound[3][1])
 raw=once(root/'H.events',39845888)
 result.update(journal_sha=sha(raw),size=len(raw))
 chain=grant
 last=bound[2]
 counts=dict(START=0,CONSUME=0,OK=0,STOP=0,CLOSED=0)
 bad=0
 for n,line in enumerate(raw.splitlines(keepends=True)):
  t,pid,kind,item,idx,seq,prev=json.loads(line)
  good=all(type(x) is int for x in (t,pid,idx,seq)) and last<=t<=stop[3] and pid==first[2] and prev==chain and wire([t,pid,kind,item,idx,seq,prev])==line
  if kind in counts:counts[kind]+=1
  else:good=False
  if n==0:result['head_sha']=sha(line)
  if n==0:good &= (kind,item,idx,seq)==('START','-',0,0)
  elif kind=='STOP':good &= (item,idx,seq)==('-',0,n//2) and n+1==len(raw.splitlines())
  elif n<=2*len(order):
   j=(n-1)//2
   good &= (kind,item,idx,seq)==(('CONSUME' if n%2 else 'OK'),*order[j],j+1)
  else:good &= n==2*len(order)+1 and (kind,item,idx,seq)==('CLOSED','-',0,len(order))
  chain=sha(line)
  if n==1:good &= t<=first[3] and first[4]==chain
  if n==2:good &= t>=first[3]
  last=t
  bad+=int(not good)
 result.update(counts=counts,tail_sha=chain,invalid=bad,complete_pairs=bad==0 and counts['START']==1 and counts['CONSUME']==counts['OK']==len(order))
 need(bad==0)
 result['H_closed']=result['complete_pairs'] and counts['CLOSED']==1 and counts['STOP']==0
 seeds=(20261006,20261007,20261008)
 result['lease']=[exists(base/(run+'.lease'+str(i))) for i in seeds]
 result['claim06']=exists(base/(run+'.claim20261006'))
 result['weight06_record']=exists(root/'20261006.events')
 result['gpu06']=[exists(base/(run+'.gpu20261006_'+str(i))) for i in (0,1)]
 consume=None
 if result['weight06_record']:
  wr=once(root/'20261006.events',4096)
  events=[]
  prev=grant
  wt=last
  for ln in wr.splitlines(keepends=True):
   a=json.loads(ln)
   t,pid,kind,key,idx,seq,link=a
   need(wire(a)==ln and pid==waits['child1'] and wt<=t<=stop[3] and link==prev)
   need(kind in counts and idx==0 and key==('weight_20261006' if kind in ('CONSUME','OK') else '-'))
   events.append(kind)
   need(seq==events.count('CONSUME'))
   prev=sha(ln)
   wt=t
   if kind=='CONSUME':consume=prev
  need(' '.join(events) in ('START','START STOP','START CONSUME','START CONSUME OK','START CONSUME STOP','START CONSUME OK CLOSED'))
  result['weight06_order']=events
  result['weight06_journal_sha']=sha(wr)
 cpu=json.loads(once(root/'cpu.closed',8192))
 need(cpu[0]==chain and cpu[2]=='a763acddf3fadd11ea9120e5a298e498f7d8946cadac2bb4e9ae9f6d0ec60f38' and last<=cpu[3]<=stop[3])
 need([r['seed'] for r in cpu[1]]==list(seeds) and all(r['grant']==grant and r['pid']==waits['child'+str(i+1)] for i,r in enumerate(cpu[1])))
 result['cpu_bound']=True
 lease=json.loads(once(base/(run+'.lease20261006'),1024))
 need(lease[:2]==bound[:2] and lease[3]==[bound[3][0],waits['child1'],cpu[1][0]['birth'],chain])
 result['lease_bound']=True
 if result['claim06']:
  claim=json.loads(once(base/(run+'.claim20261006'),1024))
  need(claim[:2]==bound[:2] and claim[3][0]==bound[3][0] and claim[3][2:]==[waits['child1'],cpu[1][0]['birth'],consume])
  result['claim_bound']=True
except BaseException as exc:
 result['hold']=type(exc).__name__
 print(json.dumps(result,sort_keys=True))
 sys.exit(1)
print(json.dumps(result,sort_keys=True))
PY
