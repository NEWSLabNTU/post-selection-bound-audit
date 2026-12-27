set -eu
cd /home/thsxw
/usr/bin/python3 -I -B -S - <<'ADMIN'
import os,json,stat,hashlib,socket,time
from pathlib import Path
def need(v):
 if not v:raise ValueError('hold')
def read(p):
 s=p.lstat()
 need(p.resolve()==p and stat.S_ISREG(s.st_mode) and s.st_uid==1000090 and stat.S_IMODE(s.st_mode)==0o600)
 return p.read_bytes()
def sha(b):return hashlib.sha256(b).hexdigest()
d=Path('/home/thsxw/WF_CPU_CALLBACK28')
s=d.parent/'WF_CPU_CL1328/state'
r=d.parent/'WF-MAIN-CL1313-a01'
need(socket.gethostname()=='newslab-server-241')
a=json.loads(read(d/'start'))
need(a['envelope']=='a96ebbe86fcb47b92b7fdd44c0fd2bd594406c08380d6c710ea9691ee4cc7ec8')
out=dict(at=time.time_ns(),start=a,outer=None)
for f in (d/'bound',d/'closed',s/'CPU.parent27',s/'CPU.registration.json',s/'CPU.accept27',s/'CPU.claim',s/'CPU.exit27',s/'CPU.HOLD',s/'CPU.recipient27',r/'HOLD.json',r/'internal.json',r.with_name(r.name+'.server23')/'HOLD.json'):
 if f.is_file():out[str(f.relative_to(d.parent))]=sha(read(f))
if (d/'outer.rc').is_file():out['outer']=int(read(d/'outer.rc'))
if (s/'CPU.exit27').is_file():out['child']=json.loads(read(s/'CPU.exit27'))['rc']
out['steps']=[i for i,f in enumerate(['prelabel','WF-MAIN-CL1313-06-a01','WF-MAIN-CL1313-07-a01','WF-MAIN-CL1313-08-a01','pool']) if (r/f/'exit.json').is_file()]
print(json.dumps(out,sort_keys=True))
ADMIN
