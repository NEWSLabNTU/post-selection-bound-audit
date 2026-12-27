"""Only Linux PC synthetic fixtures. No site, no original diagnostic."""
import os,sys,hashlib,json,io,contextlib
from pathlib import Path
w=Path(__file__).resolve().parent;mt=w.parents[3]/'cl1330_keyan10/mt'
assert str(w).startswith('/mnt/d/') and 'microsoft' in os.uname().release.lower()
sys.path.insert(0,str(w))
import bound as b
assert b.sha((w/'bound.py').read_bytes())=='57698a38a8444cd221d1e520360b512821681ed3880b997952e046d38d57906a'
os.umask(0o077)
root=Path('/tmp')/('cl1330_diag_'+sys.argv[1]);root.mkdir()
read=b.read
def test(seed,corrupt):
 home=root/(seed+str(corrupt));home.mkdir()
 b.HOME=home
 host,kind,dest,item,folder,auth,pin=b.ORIG[seed]
 path=home/('MT_CL1330_DIAG_'+seed)
 path.mkdir();os.chdir(path)
 review=b'fixture'
 for key,value in [('collect.py',(w/'bound.py').read_bytes()),('owner',(mt/'OWNER08P_r2.txt').read_bytes()),('request',(mt/'DECISION_07B.md').read_bytes()),('review',review)]:
  (path/key).write_bytes(value)
 b.socket.gethostname=lambda:host
 ids=iter((1000090,path.stat().st_uid))
 b.os.getuid=lambda:next(ids)
 b.os.geteuid=lambda:1000090
 # Read real local fixed code and ruling hashes. Inject synthetic in-memory file contents only.
 n=1615 if seed=='06' else 1442
 def diag(k):
  count=537+(k<3150786-5858*537)
  row=dict(action0=138 if k!=2 else 3,peak_mm=5.0 if k in (0,1) else 3.0,mode0=0,t0=23,xy='x',affected=[0],key=[0,1,2],touches_top=k==1,touches_six=k in (1,2))
  d=dict(k=k,counts=dict(all64=[count,5.0 if k in (0,1) else 3.0,1,int(k<n)]),above1=[row] if k<n else [])
  if seed=='07':d.update(above1=d['above1'],details=['ignored'],union=['ignored'])
  return b.enc(d)
 orig=b'original'
 fps=b.enc({str(home/folder/f'{k:04}.json'):b.sha(diag(k)) for k in range(5858)})
 old=b.enc(dict(authority=b.sha(orig),release=False,fingerprints=b.sha(fps)))
 job=home/('MT_CL1330_'+kind)
 b.ORIG[seed]=host,kind,dest,item,folder,b.sha(orig),b.sha(old)
 records={job/'EXIT':b'0\n',job/'receipt':('SEALED '+kind+' '+b.sha(old)+'\n').encode(),home/dest/'START':orig,home/dest/item:old,home/dest/'fingerprints':fps}
 seen=set()
 def get(p,pin=None):
  assert p not in seen;seen.add(p)
  if p.parent==home/folder:
   k=int(p.stem);v=diag(k)
   if corrupt and k==17:v+=b' '
  elif p.parent==path:v=p.read_bytes()
  else:v=records[p]
  if pin:b.need(b.sha(v)==pin)
  return v
 b.read=get
 stdout=io.StringIO()
 try:
  with contextlib.redirect_stdout(stdout):b.run(seed,b.sha((w/'bound.py').read_bytes()),b.sha(review))
 except ValueError:
  assert corrupt and (path/'HOLD').exists() and not (path/'TARGETS').exists()
  print(seed,'wrong pin at ordinal 17 -> HOLD')
  return
 assert not corrupt and (path/'TARGETS').stat().st_mode&0o777==0o400
 rows=json.loads((path/'TARGETS').read_bytes())
 assert [r[0] for r in rows]==[0,1,2] and [r[1] for r in rows]==[128,128,0]
 result=json.loads(stdout.getvalue());h=result.pop('receipt');assert result.pop('state')=='CLOSED'
 assert b.sha((path/'CLOSED').read_bytes())==h and b.enc(result)==(path/'CLOSED').read_bytes()
 assert b.sha((path/'TARGETS').read_bytes())==result['private_sha']
 assert result['counts']['targets']==3 and result['counts']['over']==n
 assert 'key' not in stdout.getvalue() and 'action0' not in stdout.getvalue()
 print(seed,'5858 single pass, 3 groups, ties, exact hashes, bounded outputs')
for seed in ('06','07'):
 test(seed,False);test(seed,True)

