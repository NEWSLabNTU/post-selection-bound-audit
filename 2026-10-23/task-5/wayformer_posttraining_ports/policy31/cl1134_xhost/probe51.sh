nvidia-smi --query-gpu=index,name,memory.total,memory.free,driver_version --format=csv
set -eu
umask 077
cd /mnt/disk1/thsxw/cl1134_wf_xhost
test "$(pwd -P)" = /mnt/disk1/thsxw/cl1134_wf_xhost
mkdir cpu_check51
export HOME="$PWD/cpu_check51" TMPDIR="$PWD/cpu_check51" XDG_CACHE_HOME="$PWD/cpu_check51" MPLCONFIGDIR="$PWD/cpu_check51"
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled
date -Is
for i in 0; do
nice -n 19 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - "$i" <<'PY'
"""CL1151 CPU identity probe. One history action."""
import csv,sys,json,os,hashlib,importlib.metadata as md
from pathlib import Path
from types import SimpleNamespace
R=Path('/mnt/disk1/thsxw/cl1134_wf_xhost')
BASE=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
EXE=BASE/'env/miniforge3/envs/unitraj_cu128/bin/python'
SITE=EXE.parent.parent/'lib/python3.10/site-packages'
LAUNCH={'20261006':'6bd4536d89f50b72e5f5052b103ac8956b2059294d95581dfd2f1f231217d2fe','20261007':'0d9290bed72cbec7d29416a3c045fb565056639d83f94c0089e8bb5b1813830c','20261008':'c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b'}
def sha(b):return hashlib.sha256(b).hexdigest()
def canon(x):return json.dumps(x,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode()
def need(ok,msg):
 if not ok:raise ValueError(msg)
def read(p,h):
 need(p.resolve()==p and p.is_file(),'path '+p.name)
 b=p.read_bytes()
 need(sha(b)==h,'digest '+p.name)
 return b
def checkfiles(base,items):
 return {n:sha(read(base/n,h)) for n,h in items.items()}
def rows():
 b=read(R/'identity.tsv','84bf45e3fc3afb7d2ead2cf377bcaf07903c6c9f1dce167c89da093fc6492579')
 return list(csv.DictReader(b.decode().splitlines(),delimiter='\t'))
def model(r,cpu):
 need(Path(sys.executable)==EXE and sys.flags.isolated and sys.flags.no_site and not sys.flags.optimize,'interpreter')
 need(os.getcwd()==str(R) and R.resolve()==R,'root')
 seed=r['seed']
 launch=read(R/'bindings'/(seed+'.json'),LAUNCH[seed])
 v={k:x['value'] for k,x in json.loads(launch)['fields'].items()}
 need(str(v['seed'])==seed,'seed')
 checkfiles(R/'entry',v['entry_code_sha256'])
 sources=checkfiles(R/'source',v['bound_source_sha256'])
 imports=checkfiles(SITE,v['bound_import_sha256'])
 checkfiles(SITE,v['site_pth_bindings']['files'])
 code=sha(canon([(p.name,sha(p.read_bytes())) for p in sorted((R/'wfledger').glob('*.py')) if p.resolve()==p]))
 need(code==r['code_sha256'] and not any(p.is_symlink() for p in (R/'wfledger').iterdir()),'ledger code')
 packages=json.loads(read(R/'bindings/packages.json','5ed87862b3f750a852edac4d055c394f79f64556938146830abe5a25ab44c946'))
 actual={}
 for d in md.distributions(path=[str(SITE)]):
  k=d.metadata['Name'].lower().replace('_','-')
  if k in packages:
   need(k not in actual,'duplicate package')
   actual[k]=dict(version=d.version,record_sha256=sha((d.read_text('RECORD') or '').encode()))
 delta=sorted(k for k in packages if actual.get(k)!=packages[k])
 need(cpu and os.environ['CUDA_VISIBLE_DEVICES']=='','CPU only')
 sys.path[:0]=[str(R/'entry'),str(R),str(SITE),str(BASE/'repos/MetaDrive'),str(BASE/'repos/ScenarioNet')]
 import train_entry
 from omegaconf import OmegaConf
 import torch
 torch.set_num_threads(1)
 torch.set_num_interop_threads(1)
 from wfledger.adapter import load_wayformer_checkpoint
 v['unitraj_root']=str(R/'source')
 for k in ('method_yaml','upstream_config_yaml'):
  v[k]['path']=str(R/'source'/'unitraj'/v[k]['path'].split('/unitraj/')[1])
 cfg=train_entry.resolve_model_config(SimpleNamespace(OmegaConf=OmegaConf),v)
 conf=sha(canon((sha(launch),OmegaConf.to_container(cfg,resolve=True))))
 need(conf==r['configuration_sha256'],'configuration')
 route,_,factory=train_entry.load_wayformer_route(v)
 fields=dict(route=route['loaded'],sources=sources,imports=imports,packages=actual)
 src=sha(canon(fields))
 if cpu:
  print('ROUTE',sorted(route['loaded']))
  print('CPU',seed,sys.version.split()[0],torch.__version__,os.nice(0),sorted(os.sched_getaffinity(0)),os.environ.get('CUDA_VISIBLE_DEVICES')=='')
  print('DIGESTS',conf,code,src,'source expected',r['source_sha256'],'different RECORD',delta)
  print('DIAGNOSTIC ONLY same loaded route with historical package metadata',sha(canon(dict(fields,packages=packages))))
 else:need(src==r['source_sha256'],'source')
 ck=R/'weights'/(seed+'.ckpt')
 need(ck.resolve()==ck,'checkpoint path')
 a=load_wayformer_checkpoint(lambda:factory(cfg),ck,r['checkpoint_sha256'],config_sha256=conf,source_sha256=src,device='cpu')
 need(str(torch.__version__)=='2.11.0+cu128','torch')
 if cpu:
  need(not torch.cuda.is_initialized() and all(p.device.type=='cpu' for p in a.model.parameters()),'CPU only')
  print('STRICT_CPU_LOADED',seed,sum(p.numel() for p in a.model.parameters()),'source_match',src==r['source_sha256'],'ELIGIBLE',not delta and src==r['source_sha256'])
 return a
os.sched_setaffinity(0,sorted(os.sched_getaffinity(0))[:4])
import base64,zlib
r=rows()[0]
a=model(r,True)
import numpy as np,torch
from wfledger.history import load_cache_index,load_window,AGENT_FIELDS,build_action
ix=load_cache_index(R/'cache','7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d')['windows']
w=load_window(R/'cache',ix[0])
arr,_=build_action(w,w.actions[0])
batch={k:np.stack([arr[k]]) for k in AGENT_FIELDS}
batch.update({k:np.broadcast_to(v,(1,)+v.shape).copy() for k,v in w.maps.items()})
out=a.forward(batch)
mods={k:str(vars(m).get('__file__') or '') for k,m in list(sys.modules.items()) if m is not None}
mapped=sorted({s[5] for line in Path('/proc/self/maps').read_text().splitlines() if len(s:=line.split(None,5))==6 and s[5].startswith('/')})
need(not torch.cuda.is_initialized(),'GPU initialized')
print('CPU forwards expected=1 observed=1','shapes',[x.shape for x in out],'cuda initialized expected=False observed=',torch.cuda.is_initialized())
rec={}
gpu={}
wanted=json.loads((R/'bindings/packages.json').read_bytes())
for d in md.distributions(path=[str(SITE)]):
 k=d.metadata['Name'].lower().replace('_','-')
 if k in wanted or k.startswith(('cuda','nvidia','triton','cudnn','nccl','cutlass','cupy')):
  raw=d.read_text('RECORD')
  if k in wanted:rec[k]=raw
  else:gpu[k]=[d.version,sha(raw.encode()) if raw else None]
def filehash(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for chunk in iter(lambda:f.read(4<<20),b''):h.update(chunk)
 return h.hexdigest()
files={}
for path in sorted(set(mods.values())|set(mapped)):
 if not path.startswith('/'):continue
 p=Path(path)
 if not (p.is_relative_to(BASE) or p.is_relative_to(R)):continue
 real=p.resolve()
 if not (real.is_relative_to(BASE) or real.is_relative_to(R)) or not real.is_file():continue
 files[path]=filehash(real)
data=canon(dict(seed=r['seed'],modules=mods,maps=mapped,files=files,records=rec,gpu=gpu,cuda=torch.version.cuda,site=str(SITE)))
print('DATA',sha(data),len(mods),len(mapped),len(files),len(rec),len(gpu))
print('BLOB '+base64.b64encode(zlib.compress(data,6)).decode())
PY
done
date -Is
