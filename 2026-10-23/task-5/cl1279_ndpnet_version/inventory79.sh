set -eu
a=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
date -Is
nvidia-smi --query-gpu=index,name,uuid,memory.free,utilization.gpu --format=csv,noheader
CUDA_VISIBLE_DEVICES= "$a/venv/bin/python" -B - "$a" <<'PY'
import os,sys,importlib.util as u,importlib.metadata as m,hashlib,re,time
from pathlib import Path as P
a=P(sys.argv[1])
def show(p):
 p=P(p)
 if not p.is_file():return
 z=p.stat()
 print(str(p),z.st_size,z.st_mtime_ns,z.st_ctime_ns,'sha',hashlib.sha256(p.read_bytes()).hexdigest() if z.st_size<8000000 else 'n/a')
print('py',sys.version,sys.executable,sys.prefix,sys.base_prefix)
show(sys.executable)
show(a/'venv/pyvenv.cfg')
print('resolved',u.find_spec('torch').origin)
for root in dict.fromkeys(sys.path):
 if not root:continue
 b=P(root)
 if not b.is_dir(): continue
 for d in m.distributions(path=[root]):
  if d.metadata.get('Name','').lower()!='torch':continue
  print('dist',d.version,d._path,'owner_of_init',any(str(f)=='torch/__init__.py' for f in d.files or []))
  for f in ('METADATA','PKG-INFO','RECORD','INSTALLER','direct_url.json'):
   show(d._path/f)
 for sub in ('__init__.py','version.py'):
  p=b/'torch'/sub
  if p.is_file():
   show(p)
   if sub=='version.py':
    print([x for x in p.read_text().splitlines() if x.startswith(('__version__','cuda','git_version'))][:3])
 for p in sorted((b/'torch').glob('_C*.so')):show(p)
for root in (P(sys.prefix),P(sys.base_prefix)):
 for p in (root/'conda-meta').glob('*torch*.json'):show(p)
for b in (a,P(str(a)+'_s08_20261211')):
 for p in sorted((b/'runtime').glob('ndp*formal*')):
  print('formal',p,[(x.name,x.stat().st_size,x.stat().st_mtime_ns) for x in p.iterdir() if x.is_file()][:24])
for p in P('/proc').glob('[0-9]*'):
 try:
  if p.stat().st_uid!=os.getuid() or p.name==str(os.getpid()):continue
  cmd=(p/'cmdline').read_bytes().split(b'\0')
  if not any(x.endswith((b'/n0_ledger_r5.py',b'/predict_ledger_243_ndpnet.py',b'/n0_ledger_r4.py')) for x in cmd):continue
  z=[x.split()[-1] for x in (p/'maps').read_text().splitlines() if '/torch/' in x and ('/libtorch_cuda.so' in x or '/_C.' in x)]
  print('same project only',p.name,cmd[0],os.readlink(p/'exe'),sorted(set(z)))
 except (OSError,ValueError):continue
PY
