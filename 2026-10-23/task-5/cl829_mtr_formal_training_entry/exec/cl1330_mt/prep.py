import json,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
X=D.parent
c=D/'review3/code'
f=X/'handoff_20261206/recovery16/observed/6249/MTR_WOMD_S20261006_NAS.json'
assert hashlib.sha256(f.read_bytes()).hexdigest()=='efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548'
cfg=json.loads(f.read_bytes())
v={k:x['value'] for k,x in cfg['fields'].items() if isinstance(x,dict) and 'value' in x}
v['mtr']=cfg['mtr']
entry='/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo'
files={prefix+'/'+k:h for prefix,key in [(entry,'entry_code_sha256'),(v['unitraj_root'],'bound_source_sha256')] for k,h in v[key].items()}
for x in (v['mtr']['anchors'],v['method_yaml'],v['upstream_config_yaml']):
 assert files.get(x['path'],x['sha256'])==x['sha256']
 files[x['path']]=x['sha256']
(D/'files06.json').write_text(json.dumps(files,sort_keys=True,indent=1))
modules={n:(c/n).read_text() for n in ['deps241.py','native_build.py','mtr_adapter.py','trial_eval.py','trial_stats.py','EDITABLE241.tsv']}
src="""set -eu
date -Is
/usr/bin/nice -n 19 /usr/bin/ionice -c3 /usr/bin/python3 -IBS - <<'PY'
import os,subprocess,sys,hashlib,json
from pathlib import Path
"""+'files='+repr({p:h for p,h in files.items() if p.endswith(('.py','.so'))})+'\nmodules='+repr(modules)+'\nentry='+repr(entry)+'\n'+"""
env='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
venv='/home/thsxw/cl870_mtr_5090_short/venv'
pred=venv+'/bin/python'
cfg='8f00da4f6fe7b532f8c933ce824c6e0fefd72d321bbe36f12ab08b788f9be305'
cmd=['/usr/bin/bwrap','--unshare-all','--die-with-parent','--new-session','--clearenv','--ro-bind','/usr','/usr','--symlink','usr/lib','/lib','--symlink','usr/lib64','/lib64','--proc','/proc','--dev','/dev','--tmpfs','/tmp','--ro-bind',env,env,'--dir','/app','--chdir','/app','--dir',venv+'/bin','--symlink',env+'/bin/python3.10',pred]
fds=[]
for n,data in modules.items():
 fd=os.memfd_create('source');fds.append(fd)
 assert os.write(fd,data.encode())==len(data.encode())
 os.lseek(fd,0,0)
 cmd+=['--ro-bind-data',str(fd),'/app/'+n]
for row in modules['EDITABLE241.tsv'].splitlines():
 h,p=row.split();files[p]=h
for n,h in [(venv+'/pyvenv.cfg',cfg),(venv+'/lib/python3.10/site-packages/runtime_read_only.pth','ff723a49038b765d0788202752e0e8824a7fc567b9c93e2f241b86a51d73d829')]:files[n]=h
for i,(n,h) in enumerate(files.items()):
 p=Path(n)
 if not(p.resolve()==p and p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==h):
  print('HOLD_SOURCE',i);sys.exit(1)
 cmd+=['--ro-bind',n,n]
print('source matches',len(files),flush=True)
for k,v in dict(PATH='/usr/bin',CUDA_VISIBLE_DEVICES='',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',HDF5_PLUGIN_PATH='/nonexistent',HOME='/tmp',CUDA_DEVICE_ORDER='PCI_BUS_ID',CUBLAS_WORKSPACE_CONFIG=':4096:8',PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True',PYTHONHASHSEED='20261006').items():cmd+=['--setenv',k,v]
guest='''import sys,os,hashlib,json
from pathlib import Path
try:
 import deps241
 deps241.imports_only(*sys.argv[1:])
 import torch,numpy
 paths=sorted({x.split(maxsplit=5)[5] for x in Path('/proc/self/maps').read_text().splitlines() if len(x.split(maxsplit=5))==6 and x.split(maxsplit=5)[5].startswith('/') and '.so' in x.split(maxsplit=5)[5]})
 libs={p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in paths}
 print('IMPORT',torch.__version__,numpy.__version__,len(libs),hashlib.sha256(json.dumps(libs,sort_keys=True).encode()).hexdigest())
except BaseException as e:
 tb=sys.exc_info()[2];frames=[]
 while tb:
  frames.append((Path(tb.tb_frame.f_code.co_filename).name,tb.tb_lineno))
  tb=tb.tb_next
 print('HOLD_IMPORT',type(e).__name__,frames,getattr(e,'name',None))
 sys.exit(1)'''
p=subprocess.run(cmd+[pred,'-Bsu','-c',guest,entry,cfg],env={'PATH':'/usr/bin'},pass_fds=fds,capture_output=True,stdin=subprocess.DEVNULL)
for line in p.stdout.splitlines():
 if line.startswith((b'IMPORT ',b'HOLD_IMPORT ')):print(line.decode())
print('probe exit',p.returncode,'stderr_sha',hashlib.sha256(p.stderr).hexdigest())
sys.exit(p.returncode)
PY
date -Is
"""
(D/'import06.sh').write_bytes(src.encode())