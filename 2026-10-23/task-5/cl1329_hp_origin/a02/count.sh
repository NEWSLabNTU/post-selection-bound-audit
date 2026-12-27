set -eu
/usr/bin/python3 -IBS - <<'PY'
import os,stat,socket,json,csv,io,hashlib,base64,collections,sys
from pathlib import Path
run='HP07-a02'
grant='694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6'
uid=1000090
base=Path('/home/thsxw/cl131/cl1005_multiobj/heldout/pair1303_a02')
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
 plan=base64.b64decode('cnVuCXN0YXRlCXBoYXNlCWl0ZW0JbWVtYmVycwloaXN0b3JpY2FsX2JpbmRpbmdzCkhQMDctYTAyCU5PVF9TUEVOVAlICWF0dHJpYnV0ZXMJMQljNGFkZDViM2QxZWNmMjljZDk0ODUzYjc3ODY1ZDE1NGUxYTJiOGIxZDQ1MWFiOWQ0NDRmZDYwODllNmFhNDMwCkhQMDctYTAyCU5PVF9TUEVOVAlICWNhY2hlCTk2MzYJZWRjY2MyYjZiYTk1M2Q2ZTU3ZWZlZGNiMmM2MTFiNzE1NWRkNmFlOGQ5Njk4NmYzODI2OTRiNjJjZTVlZjhhOCs5MDhmMzM0MGNhNTVjYmRlZjI3ZGY3ZGM0YWRiNzY1OWRhZmZmZmEwYTc2NjdiY2I3Njg2MDRjMmYzNzhhZDg4CkhQMDctYTAyCU5PVF9TUEVOVAlICWNvbW1vbgkxCTkzZGMxMjQyYTdkNzFjMmFjMjk3YjJiNjljODIxNzkzNTU4OGJhZTA1YTA2MDEyNDhkODNmZWQ3NGJkM2Q1YzUKSFAwNy1hMDIJTk9UX1NQRU5UCUgJbGVkZ2VyXzIwMjYxMDA2CTQ4MTkJYzEzNzhmYzFlMTllNGQ2YWI5NGIyYzc2MDc5NWMzZmRhM2FlODVkMjhkYWRhMjVmZDFjOTEzMTQ4NTY0M2RmMSs1NjU5YmFkNTNmM2I0NzFjZDJmOTA4NzFmZDY2YTEzZDc0MDEyY2Y0YTBlYmM2M2VmYTI4MDIxMzg2ZmY1NGU2CkhQMDctYTAyCU5PVF9TUEVOVAlICWExXzIwMjYxMDA2CTEJMzQxNjBmODE4YjEyMjQ5N2U1ZjMxZWJiNzhkMGNmZWI1MmU4YTRhMjdiNWU0MTNkYzNhMjQ2ZWViYTZhYTRmNApIUDA3LWEwMglOT1RfU1BFTlQJSAlmaXRfMjAyNjEwMDYJMQkyMjY1MDkzNmQwNzEwZDdiYmEwMjQ1M2Y5Y2ZjZjc5NTgzNDlkZjJmOTY4MzNhZWE0ZDhiNTJmMDA4OWU5MjY5CkhQMDctYTAyCU5PVF9TUEVOVAlICWNvbWJvXzIwMjYxMDA2CTEJNDRmNmQ1YzQ5ZGIyZDM3MGI1MTg0MTZmMDI5MDY0ZDEyNTIwY2UyNzg1ZjVkMTAzNjZlZjQ5YzZkOWViNmM0MwpIUDA3LWEwMglOT1RfU1BFTlQJSAlsZWRnZXJfMjAyNjEwMDcJNDgxOQllZTA4NmExMTMwODg3NjljOGExNjNkY2NmYmUzN2E2NDljYmVhODI4YjYzYjQyODA0ZWU4NDM4OGU5M2FlZDE2K2FkYmFiNzRmYTFkMTEwZmQyOGEzOThlODViZTI5NmRiOGRlYzQwZTkzMzZlOGU4MjhiMWZkODM5NDcxYjdlNjgKSFAwNy1hMDIJTk9UX1NQRU5UCUgJYTFfMjAyNjEwMDcJMQkyM2ZiZmE1MDE0MjNjNzhiYzU4MTA4YjkzMjc1YjY1MDU5NWVlYjMyYTA1YjQ1MDI0NmJjZTY2NDJlNGUyMTkyCkhQMDctYTAyCU5PVF9TUEVOVAlICWZpdF8yMDI2MTAwNwkxCTQ5NDU5NDg2MzU1MTAyYTBjYzZhYmQ2MzBmMTNiYTdlYzc3N2YzNjdmNWI2MDI4Y2Y0Y2QyZGRiMmM1MmJjZjAKSFAwNy1hMDIJTk9UX1NQRU5UCUgJY29tYm9fMjAyNjEwMDcJMQllODZmNjA0MmNlNmNmNmU5NzM1YjhkODk4ZmRkM2UzM2RhNmU3OTc5OTY1N2EyOTRhNmE1YzhiNGExZDMxZmVjCkhQMDctYTAyCU5PVF9TUEVOVAlICWxlZGdlcl8yMDI2MTAwOAk0ODE5CTI4MTE1MzM4MjNmMTVmODk3ZjMxYzVkZGZhYWZjZjJjYTAxODNlNmM2NGJlM2NiM2EzNmVlZmE3YTA0ZmMwNWIrMTQ0Mzc5MzA1YjliMjMxMmYyNmFkYTU1NTEyYjhhYTllZWYwNmViY2E2MWJkYWM3MjhhYjgwMzg4OTIwNGE2YgpIUDA3LWEwMglOT1RfU1BFTlQJSAlhMV8yMDI2MTAwOAkxCWEzYmFjNDYwMmIzZGIwOGFmZTcyZGVkOGJhMWMzNGE2NjU3ZTlmN2I1M2I1Y2VlNDIzZTg3YTk2NTI5NDUzNzEKSFAwNy1hMDIJTk9UX1NQRU5UCUgJZml0XzIwMjYxMDA4CTEJOTBlZjEyZjYxYWI2ZjgyNzNiMmRmNzY1NmIwOTc1MzAzYjY5ZjZhMDYwNzFkYzk3MWE4ZGE5MmNhYzBjODIxMgpIUDA3LWEwMglOT1RfU1BFTlQJSAljb21ib18yMDI2MTAwOAkxCTUwNDBkNmU1NmJjZmVlMzhhOGUwNzllYWM4NjU4ZDg4Mzg3NmQwZTUxNjFlOTkyMjcxNTIxZjMzNGZmYWY1ZGQKSFAwNy1hMDIJTk9UX1NQRU5UCXBhaXIJd2VpZ2h0XzIwMjYxMDA2CTEJODRlNTFiY2QyNmJmZmRjZmRhYzMyM2NjNzMwNjE2Y2MzMGViYzZmOTI0YTg3MzVhMDU0YzEyM2I0ZDAzZmY3MApIUDA3LWEwMglOT1RfU1BFTlQJcGFpcgl3ZWlnaHRfMjAyNjEwMDcJMQllNWZhZjAwN2QwNTYxYTc1OGE1NzY0NzBjYzM2ZjlhZWE0NDllNTQyY2E2ZmQyZTkzNmYxZWY4Yjg1NDk4NjQ1CkhQMDctYTAyCU5PVF9TUEVOVAlwYWlyCXdlaWdodF8yMDI2MTAwOAkxCTJmYzM0M2JlMmI1MGI1NGUxYWFjNTMxYWUyZjJhOWEzZjg2N2ViMmYzZjgzMTJlZDUzMTAwMGY2ZWUzOWQzODEK',validate=True)
 need(sha(plan)=='394c3c1755b5f1b2d80558b4abe174cb93201698a1158a5b3dd3970128414053')
 rows=list(csv.DictReader(io.StringIO(plan.decode()),delimiter='\t'))
 need(len(rows)==18 and all(r['run']==run and r['state']=='NOT_SPENT' for r in rows))
 order=[]
 for r in rows:
  if r['phase']!='H' or r['item']=='common':continue
  for i in range(int(r['members'])):
   if r['item']=='cache' and i==2:order.append(('common',0))
   order.append((r['item'],i))
 need(len(order)==24104 and len(set(order))==24104 and len(set(x for x,i in order))==15)
 result['plan']=sha(plan)
 result['markers']={k:exists(root/k) for k in ('intent','first.fd','cpu.closed','stop','admin.closed','pending.pc')}
 result['leases']=sum(exists(base/(run+'.lease'+str(x))) for x in (20261006,20261007,20261008))
 result['pre_failure']=exists(base/(run+'.pre_failure'))
 receipts={}
 for k,p in [('first',root/'first.fd'),('stop',root/'stop'),('bound',base/(run+'.bound')),('exit',base/(run+'.exit'))]:
  b=once(p,4096)
  receipts[k]=json.loads(b)
  result[k+'_sha']=sha(b)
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
except BaseException as exc:
 result['hold']=type(exc).__name__
 print(json.dumps(result,sort_keys=True))
 sys.exit(1)
print(json.dumps(result,sort_keys=True))
PY
