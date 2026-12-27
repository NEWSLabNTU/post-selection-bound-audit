nvidia-smi --query-gpu=index --format=csv
set -eu
cd /mnt/disk1/thsxw/cl1134_wf_xhost
test "$(pwd -P)" = /mnt/disk1/thsxw/cl1134_wf_xhost
export CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
nice -n 19 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'PY'
import json,hashlib,csv,sys,os,importlib.metadata as md
from pathlib import Path
from types import SimpleNamespace
root=Path.cwd()
site=Path(sys.executable).parent.parent/'lib/python3.10/site-packages'
print('python',sys.version,sys.executable,'nice',os.nice(0))
def sha(b):return hashlib.sha256(b).hexdigest()
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False,separators=(',',':')).encode()
def cmp(k,a,b):
 print('IDENTITY',k,a,b,a==b)
def bound(path):
 assert path.resolve()==path
 return sha(path.read_bytes())
for p in site.glob('__editable*finder.py'):
 if p.resolve()==p:
  for l in p.read_text().splitlines():
   if l.startswith('MAPPING'):print('editable origin',p.name,l[:230])
dists=json.loads((root/'bindings/packages.json').read_bytes())
seen={}
for d in md.distributions(path=[str(site)]):
 k=d.metadata['Name'].replace('_','-').lower()
 if k not in dists:continue
 assert k not in seen
 seen[k]=dict(version=d.version,record_sha256=sha((d.read_text('RECORD') or '').encode()))
 print('PACKAGE',k,dists[k]['version'],d.version,dists[k]['record_sha256'],seen[k]['record_sha256'],dists[k]==seen[k],str(d._path/'RECORD'))
print('absent',sorted(set(dists)-set(seen)))
sys.path[:0]=[str(root/'entry'),str(site)]
import train_entry
from omegaconf import OmegaConf
for r in csv.DictReader((root/'identity.tsv').open(),delimiter='\t'):
 s=r['seed']
 raw=(root/'bindings'/(s+'.json')).read_bytes()
 v={k:x['value'] for k,x in json.loads(raw)['fields'].items()}
 if s=='20261006':
  for base,files in [(root/'entry',v['entry_code_sha256']),(root/'source',v['bound_source_sha256']),(site,v['bound_import_sha256']),(site,v['site_pth_bindings']['files'])]:
   for name,expected in files.items():
    p=base/name
    cmp(str(p),expected,bound(p) if p.is_file() else 'absent')
  cmp('ledger',r['code_sha256'],sha(canon([(p.name,bound(p)) for p in sorted((root/'wfledger').glob('*.py'))])))
 for k in ['method_yaml','upstream_config_yaml']:
  v[k]['path']=str(root/'source'/'unitraj'/v[k]['path'].split('/unitraj/')[1])
 cfg=train_entry.resolve_model_config(SimpleNamespace(OmegaConf=OmegaConf),v)
 cmp('config'+s,r['configuration_sha256'],sha(canon((sha(raw),OmegaConf.to_container(cfg,resolve=True)))))
print('END')
PY
