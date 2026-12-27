set -eu
umask 077
ulimit -c 0
date -Is
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
/home/thsxw/cl820/cl823/venv/bin/python -I -B - <<'PY'
import os,sys,socket,pwd,json,stat,hashlib
from pathlib import Path
def need(q):
 if not q:raise RuntimeError('HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
def get(p,h=None):
 a=p.lstat()
 need(stat.S_ISREG(a.st_mode) and a.st_nlink==1 and a.st_uid==os.getuid() and p.resolve()==p)
 b=p.read_bytes()
 need(h is None or sha(b)==h)
 return b
need(socket.gethostname()=='newslab-118-server' and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
p=Path('/mnt/renegade/thsxw/DT-B1-CL1322-07-a01')
a=p/'all';c=p/'package'
mh='67ba0ed5a0d61e471e62ff42f76d44d82b018918fbf86a39e4bd3b02b0de9c50'
th='20c09a75b2ffbe20cd578b3c694d7d248e4ddda0af7fbfd0e2eed78a6cc20a96'
start=json.loads(get(a/'start','edf20edf4677541afbcf1609b6d09fd24039971bb08e606e837e04c4127d945e'))
need(start['manifest']==mh and start['ticket']==th)
get(p/'binding','6e5bc7011779a5ca82c9f7ca33b92df41021de7db7fec080cc1732fdf8151a64')
get(p/'reservation','cbccc9ecc6784e1eb2a7857981438097ddb878e6a883be8c49e359180835d455')
def live(m):
 q=Path('/proc')/str(m['pid'])
 try:return q.stat().st_uid==os.getuid() and sha((q/'cmdline').read_bytes())==m['cmd']
 except FileNotFoundError:return False
rc=p/'issue/rc'
stop=any(os.path.lexists(a/x) for x in ('STOP','YIELD'))
print('STOP/YIELD expected false observed',stop,'complete expected true observed',(a/'complete').is_file())
exits=[]
for j in range(3):
 w=a/('20261007.%d'%j)
 value=json.loads(get(w/'exit'))['rc'] if (w/'exit').is_file() else None
 exits.append(value)
 print('lane',j,'expected 0 observed',value,'live',live(json.loads(get(w/'spawn'))) if (w/'spawn').is_file() else False)
print('outer expected 0 observed',get(rc).strip() if rc.is_file() else None,'parent live',live(start))
if stop or any(x not in (None,0) for x in exits):raise RuntimeError('hold')
if not rc.is_file():
 need(live(start));print('PENDING no admission');sys.exit(0)
need(get(rc)==b'0\n' and exits==[0,0,0] and not live(start))
manifest=json.loads(get(c/'MANIFEST.B1',mh))
need(len(manifest)==17 and {x.relative_to(c).as_posix() for x in c.rglob('*') if not x.is_dir()}==set(manifest)|{'MANIFEST.B1'})
for n,h in manifest.items():get(c/n,h)
sys.path.insert(0,str(c))
from admit22 import prior07
prior=prior07(mh)
need(prior['ticket']==th)
print('07 LINKED CLOSE',json.dumps(prior,sort_keys=True))
PY
date -Is
