set -eu
cd /home/thsxw
/usr/bin/python3 -I -B -S - <<'PY'
from pathlib import Path as P
import json,os,time,socket,stat,hashlib
def need(v):
 if not v:raise ValueError('hold')
home=P('/home/thsxw')
D=home/'WF_CPU_CALLBACK28'
S=home/'WF_CPU_CL1328/state'
R=home/'WF-MAIN-CL1313-a01'
A=R.with_name(R.name+'.server23')
def read(p):
 st=p.lstat()
 need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o600)
 with os.fdopen(os.open(p,os.O_NOFOLLOW|os.O_RDONLY),'rb') as f:
  b=f.read()
  a=os.fstat(f.fileno())
 need((st.st_dev,st.st_ino,st.st_ctime_ns,st.st_size)==(a.st_dev,a.st_ino,a.st_ctime_ns,len(b)))
 return b
def raw(p,pin):
 data=read(p)
 need(hashlib.sha256(data).hexdigest()==pin)
 return json.loads(data)
need(socket.gethostname()=='newslab-server-241' and os.getuid()==1000090)
r=raw(S/'CPU.registration.json','7a7561e3f78aabcbcf66d2661b53afb551f76da20e28da66f00ee5f22e633102')
raw(S/'CPU.accept27','cf1b464af399dc1b52f19021b7a92fe84605609df3f5ac2a38a3d3e7c5356c72')
raw(S/'CPU.claim','a160366eb71a624d82271e3a42df9198b6acc79343f92b269e97d020c5dc49f8')
q=raw(D/'bound','ab9ddb6b073bf10dc5d588f1f179a0b57fe96070c3ca7e4d9beb9a2ee783530f')
need(r['role']=='CPU' and q['commit']=='a96ebbe86fcb47b92b7fdd44c0fd2bd594406c08380d6c710ea9691ee4cc7ec8')
a=dict(ns=time.time_ns(),k6_at_admission=q['k6'],outer=None,stages=[],held=False,closed=(D/'closed').is_file())
if (D/'outer.rc').exists():a['outer']=int(read(D/'outer.rc'))
a['held']=any(os.path.lexists(p) for p in [A/'HOLD.json',R/'HOLD.json',S/'CPU.HOLD'])
for k in ['prelabel','WF-MAIN-CL1313-06-a01','WF-MAIN-CL1313-07-a01','WF-MAIN-CL1313-08-a01','pool']:
 d=R/k
 a['stages'].append({p:((d/(p+'.json')).stat().st_mtime_ns if (d/(p+'.json')).is_file() else None) for p in ['start','commit','wait','exit']})
p=P('/proc')/str(r['pid'])
if p.exists():
 st=(p/'stat').read_bytes().rsplit(b')',1)[1].split()
 need(st[0] not in (b'Z',b'X') and int(st[1])==1688755 and int(st[19])==r['starttick'])
 need(hashlib.sha256((p/'cmdline').read_bytes()).hexdigest()==r['argv'])
 a['registrant']=st[0].decode()
print(json.dumps(a,sort_keys=True))
PY
