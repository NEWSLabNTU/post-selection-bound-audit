"""PC WSL only. Substitute all private/site records. Never execute the built command."""
import sys,os,time,hashlib,io,shutil,socket,pwd,json,subprocess,tarfile,select
from pathlib import Path
from types import SimpleNamespace as NS
w=Path(__file__).resolve().parent
assert str(w).startswith('/mnt/d/') and 'microsoft' in os.uname().release.lower()
os.umask(0o077)
x=w.parents[1]
j=x/'cl1311_mtr139_r2';rev=x.parents[1]/'cl1311_139_independent_review'
local=Path('/tmp/cl1330_mt_link08prod_pc');local.mkdir(exist_ok=True);assert local.resolve()==local and local.stat().st_uid==os.getuid();root=local/sys.argv[1]
assert root.parent==local and root.name.startswith('sim')
root.mkdir()
sys.path[:0]=[str(w),str(w/'overlay'),str(j)]
from auto139 import parent as P,handoff as H,builder as b,custody as C,terminal07 as T,gate_pc as g
sys.modules['terminal07']=T
import control,site139 as S
enc,sha=T.enc,T.sha
base=P.BASE=C.BASE=T.BASE=root/(T.RUN+'.CL1330_08')
base.mkdir()
P.RES=C.RES=T.RES=base/'reserved'
H.J=base/'journal';H.HOME=root;S.HOME=root
P.OLD=T.OLD=root/T.RUN
T.HOME=root;T.A=root/'prior';T.B=root/'later';T.JOB=root/'job';T.V=root/'transfer_root'
S.TMP=root/'fast';S.INPUT=S.TMP/'input';S.A=root/'A';S.B=root/'B'
for p in (T.OLD,T.V,T.V/'reserved',T.B,T.JOB,T.A,S.TMP,S.INPUT,S.A,S.A/'runtime',S.B):p.mkdir()
(base/'auto139').symlink_to(w/'auto139',target_is_directory=True)
# The real installation must be a regular directory. Map only the synthetic host paths.
origD=H.D
for path in ((base/'overlay'),(base/'reviews')):path.mkdir()
for f in (w/'overlay').iterdir():shutil.copyfile(f,base/'overlay'/f.name)
for n in ('CHAIN_139_CL1311_r2_review2.md','CLAIMS_CHAIN_139_CL1311_r2_review2.txt','DECISION_139_CL1311_r2.json'):
 shutil.copyfile(rev/n,base/'reviews'/n)
# Linux owner/perm metadata via WSL DrvFS is synthetic.
assert os.name=="posix"
def rd(p):
 assert p.is_file() and p.resolve()==p
 return p.read_bytes()
assert os.getuid()==os.geteuid()
socket.gethostname=lambda:'newslab-server139'
pwd.getpwnam=lambda s:NS(pw_uid=os.getuid())
def put(p,v):
 with p.open('xb') as f:f.write(v)
 return sha(v)
old={}
for p in (T.OLD/'HOLD',T.OLD/'EXIT',T.OLD/'certificate_produce.exit',T.OLD/'START.json',T.OLD/'formal.json',T.OLD/'release.json',T.V/'reserved/transfer',T.V/'reserved/HOLD',T.A/'START',T.A/'HOLD',root/'old_exit'):
 old[p]=put(p,('fixture:'+str(p)).encode())
T.LOCKS=old
P.TRANSFER=T.TRANSFER=old[T.V/'reserved/transfer']
T.PRIOR={'START':old[T.A/'START'],'HOLD':old[T.A/'HOLD'],'EXIT':old[root/'old_exit']}
T.AUTH=put(T.B/'START',b'fixture');put(T.JOB/'authority.json',b'fixture');put(T.JOB/'EXIT',b'0\n')
u=sha(b'fixture')
mt=x.parents[1]/'cl1330_keyan10/mt'
put(base/'request08',(mt/'DECISION_07B.md').read_bytes())
put(base/'owner08',(mt/'OWNER08P_r2.txt').read_bytes())
z=dict(windows=5858,actions=3150786,winner=[3150786,0,0,0],winner_changes=0,order_changes=0,set_changes=0)
z['ordered']=z['all64']=z['winner']
cs=dict(windows=5858,actions=3150786,hold_N4=False,outside_unique_max=0,S0_replaceable_outside=0,counts={'all':[3150786]+[0]*13})
v=dict(attempt='07B',run=T.RUN,authority=T.AUTH,previous=T.PRIOR,release=False,C_end='UNKNOWN',C_exit=1,original_start=old[T.OLD/'START.json'],formal=old[T.OLD/'formal.json'],failed_exit=old[T.OLD/'certificate_produce.exit'],hold=old[T.OLD/'HOLD'],private_sha=u,ordered_sha=u,fingerprints=u,summary=z,census=cs,masks=[0]*7)
supp=put(T.B/'SUPPLEMENT',enc(v));put(T.JOB/'receipt',b'SEALED 07B '+supp.encode()+b'\n')
delta=sha((w/'auto139/DELTA.tsv').read_bytes())
auth=put(base/'transfer.json',enc(dict(run=T.RUN,next_run=T.NEXT,owner='SOLE_139',pc='RETIRED',transfer=T.TRANSFER,delta=delta,package08=b.PACKAGE08,supplement=supp,issue08='UNUSED',review08=put(base/'review08',b'fixture'),scope='PRODUCTION_ONLY_PENDING_CAUSE')))
def reject(fn):
 try:fn()
 except (ValueError,AssertionError):return
 raise AssertionError('accepted invalid fixture')
reject(lambda:T.verify(u))
p=T.A/'HOLD';orig=old[p];old[p]=u;reject(lambda:T.verify(supp));old[p]=orig
assert T.verify(supp)['review']['C_exit']==1
print('prior mismatch, wrong receipt rejected')
on_claim=P.Parent.claim_sole_terminal
def claim(self,event):
 # Physical directory equality is checked by mapping the PC-only module path.
 H.D=base/'auto139'
 try:return on_claim(self,event)
 finally:H.D=origD
P.Parent.claim_sole_terminal=claim
def deliver():
 msg=rd(P.RES/'challenge');challenge=json.loads(msg)
 a=dict(challenge=sha(msg),run=T.RUN,review=challenge['review'],closed=supp,science07='NOT_ACCEPTED')
 f=dict(chain=g.CHAIN,run=T.NEXT,common='UNRESOLVED',prior_closed=supp,science06='NOT_ACCEPTED')
 c=dict(challenge=sha(msg),run=T.NEXT,common='UNRESOLVED',science_sha=sha(enc(a)),facts_sha=sha(enc(f)))
 lo=int(time.time())-5;hi=lo+600
 slot=dict(from_ns=lo*10**9,expires_ns=hi*10**9,resource_proof=u,priority_proof=u,peak_proof=None,peak_mib=None,margin_mib=None,mode='group_idle',exclusive=False,host_bytes=2**30,cpu_io_ok=True,priority_clear=True,duration_ns=10**9)
 r=dict(challenge=sha(msg),run=T.NEXT,common_sha=sha(enc(c)),resource='RESERVED_08',valid_from=lo,valid_until=hi,schedule=slot)
 records=dict(zip(C.ROLES,map(enc,(a,c,f,r))))
 pins=[sha(records[n]) for n in C.ROLES]
 reject(lambda:C.clearance(enc(dict(science07=a,common=c,facts06=f,resource=dict(r,challenge=u))),enc(dict(zip(C.ROLES,pins))),msg))
 for k0,k1,err in (('science07','science07','PASS'),('facts06','common','COMMON_CLEAR'),('common','common','COMMON_CLEAR')):
  wrong=dict(records);wrong[k0]=enc(dict(json.loads(wrong[k0]),**{k1:err}))
  reject(lambda:C.clearance(enc({k:json.loads(v) for k,v in wrong.items()}),enc({k:sha(v) for k,v in wrong.items()}),msg))
 assert challenge['exception']['production_only'] is True
 assert challenge['exception']['common']=='UNRESOLVED'
 C.receive(records,delta=delta,science_sha=pins[0],common_sha=pins[1],facts_sha=pins[2],slot_sha=pins[3])
 assert (base/'clearance.json').is_file()
 print('real challenge -> receive/clearance -> atomic rename')
read=os.read
def event(fd,n):
 os.read=read
 deliver()
 assert select.select([fd],[],[],3)[0],'inotify'
 return read(fd,n)
os.read=event
def query(*args,**kw):
 if any(str(a).startswith('--query-compute-apps') for a in args):return ''
 return '0, '+S.GPU+', 580.105.08, 12288, 0'
P.WD=S.WD=root/'volume'/'account'
P.WD.parent.mkdir()
P.WD.mkdir()
# Fixture volume owner is the local WSL user. Replace only its root sticky-bit admission.
P.validate_wd=S.validate_wd=lambda:10**12
for mod in (P,S):
 a=3150786*17113+5858*60
 assert mod.wd_room(130839504596,32000000000,a)
 assert not mod.wd_room(130839504595,32000000000,a)
 assert not mod.wd_room(130839504596,31999999999,a)
P.disk=S.disk=lambda *a:10**12
S.cmd=query;subprocess.check_output=lambda argv,**kw:query(*argv)
S.available30=P.available30=lambda:2**35
S.verify_build=lambda s:u
shutil.disk_usage=lambda p:NS(free=10**12)
for fn in (S.room30,P.room30):
 k=dict(mode='group_idle',exclusive=False,host_bytes=1024,cpu_io_ok=True,priority_clear=True,from_ns=1,expires_ns=100,duration_ns=3,peak_mib=None,margin_mib=None)
 for free,busy,now,ok in ((12288,False,2,True),(12287,False,2,False),(12288,True,2,False),(12288,False,97,False)):
  assert fn(k,now,free,busy,1024,0,12288,0)==ok
 assert fn(dict(k,mode='shared',peak_mib=12000,margin_mib=288),2,12288,True,1024,0,12288,0)
print('idle, busy, low, expired and shared gates OK')
def simulated(argv,**kw):
 assert argv[0]=='/bin/bash' and T.NEXT in argv[-1]
 top=root/T.NEXT;top.mkdir()
 with tarfile.open(fileobj=io.BytesIO(kw['input'])) as tf:
  for m in tf:
   assert m.isfile() and not Path(m.name).is_absolute() and '..' not in Path(m.name).parts
   f=top/m.name;f.parent.mkdir(exist_ok=True)
   put(f,tf.extractfile(m).read())
 assert sha(rd(top/'code/PACKAGE.sha256'))==b.PACKAGE08
 b.manifest(top/'code/PACKAGE.sha256')
 rel=control.authorize('08',b.PACKAGE08)
 assert rel['exception']['C_end']=='UNKNOWN'
 assert rel['exception']['science07']=='NOT_ACCEPTED' and rel['scientific_release'] is False
 print('production only: rejected PASS and COMMON_CLEAR, preserved failed C and science hold')
 reject(lambda:T.released(dict(rel,prior_closed=u),b.PACKAGE08))
 layout,site=S.admit('08')
 for p in layout.dirs.values():p.mkdir(mode=0o700)
 plan=site['plan']
 S.verify_paths('08',plan)
 assert layout/'formal'==S.WD/T.NEXT/'hot'/'formal' and layout/'certificate'==S.WD/T.NEXT/'cold'/'certificate'
 assert layout/'diagnostics'==top/'audit'/'diagnostics'
 reject(lambda:S.verify_paths('08',dict(plan,paths=dict(plan['paths'],cold=str(top/'cold')))))
 try:S.admit('08')
 except (ValueError,FileExistsError):pass
 else:raise AssertionError('reused a private root')
 print('WD exact boundary and short-by-one, private layout, worker paths, wrong cold path and reuse checks passed')
 assert site['gpu']['mode']=='group_idle'
 print('real inotify -> build -> archive -> control.authorize -> released -> simulated admit OK')
 return NS(returncode=0,stderr=b'',stdout=('fixture\nDEPLOYED '+T.NEXT+' '+b.PACKAGE08+' '+sha(enc(rel))+'\nDISPATCHED '+T.NEXT+'\n').encode())
subprocess.run=simulated
result=H.on_terminal(P.Parent(delta,auth),j,base/'reviews',delta)
assert result['state']=='DISPATCHED_ONLY'
reject(lambda:P.Parent(delta,auth).claim_sole_terminal(b'fixture'))
print('synthetic only, no job. original reservation preserved')


