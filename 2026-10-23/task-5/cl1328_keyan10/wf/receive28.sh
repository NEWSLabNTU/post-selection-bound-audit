set -eu
cd /home/thsxw
/usr/bin/python3 -I -B -S - <<'PY'
from pathlib import Path
import hashlib,json,socket,os,time,stat
D=Path('/home/thsxw/WF_CPU_CALLBACK28')
S=D.parent/'WF_CPU_CL1328/state'
R=D.parent/'WF-MAIN-CL1313-a01'
A=R.with_name(R.name+'.server23')
def need(v):
 if not v:raise ValueError('hold')
def read(p,pin=None):
 s=p.lstat()
 need(p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and stat.S_IMODE(s.st_mode)==0o600 and s.st_uid==1000090)
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
  b=f.read()
  a=os.fstat(f.fileno())
 need((a.st_dev,a.st_ino,a.st_ctime_ns,len(b))==(s.st_dev,s.st_ino,s.st_ctime_ns,s.st_size))
 h=hashlib.sha256(b).hexdigest()
 need(pin is None or h==pin)
 return json.loads(b),h
need(os.getuid()==1000090 and socket.gethostname()=='newslab-server-241')
s,_=read(D/'start')
need(s['envelope']=='a96ebbe86fcb47b92b7fdd44c0fd2bd594406c08380d6c710ea9691ee4cc7ec8')
need(s['pid']==1688755)
# Bounded foreground receipt only. No background process and no other command.
deadline=time.monotonic()+900
while not (D/'outer.rc').exists() and time.monotonic()<deadline:
 time.sleep(3)
if not (D/'outer.rc').exists():
 print('UNCONFIRMED',time.time_ns())
 raise SystemExit
rc,_=read(D/'outer.rc')
need(type(rc) is int)
print('OUTER',rc,time.time_ns())
if rc!=0:raise SystemExit
need(not any(os.path.lexists(p) for p in [R/'HOLD.json',A/'HOLD.json',S/'CPU.HOLD']))
u,_=read(D/'bound')
c,ch=read(D/'closed')
a,_=read(S/'CPU.accept27')
e,_=read(S/'CPU.exit27')
need(u['commit']==c['envelope']==s['envelope'])
need(c['use']==a['use']==u['approved']['aggregate']=='22b3edc704ac618c0c4629387306eacab03aaa9e5b67863245806a4069e35540')
need(u['approved']['first_read']=='464b85bdaa708985fbd841a416c53c26c117ded71d389a3165c0c9b8288a66c6')
need(e['rc']==0 and s['at']<=a['at']<=e['at']<=c['at'])
v,vh=read(S/'CPU.recipient27',c['recipient'])
need(v['use']==c['use'] and v['decision']==a['decision'] and v['downstream_release'] is False)
w,_=read(A/'internal_wait.json',v['internal_wait'])
need(w['downstream_release'] is False and w['waits']['outer_rc']==w['waits']['shell_rc']==0)
y,_=read(R/'internal.json',w['internal'])
need(len(set(y['exits']))==len(y['exits'])==5 and y['downstream_release'] is False)
q=v['summary']
need(set(q)==set('coverage gates threshold core native support W2_side_mm gain_appendix_mm commit_hwm_kib'.split()))
print('WF_SUMMARY_ONLY',ch,vh,json.dumps(q,ensure_ascii=True,allow_nan=False,sort_keys=True,separators=(',',':')))
PY
