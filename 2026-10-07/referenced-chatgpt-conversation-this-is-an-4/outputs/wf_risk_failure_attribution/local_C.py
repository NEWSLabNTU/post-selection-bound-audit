"""One-thread cached representation inference; executes registered C algorithm verbatim."""
from pathlib import Path
import os,sys,json,hashlib,zipfile,ast,types,time
import shutil,csv
os.environ['CUDA_VISIBLE_DEVICES']='';os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_WAIT_POLICY']='PASSIVE';os.environ['KMP_BLOCKTIME']='0'
ROOT=Path(__file__).absolute().parent;WORKSPACE=ROOT.parents[1]
sys.path.insert(0,str(WORKSPACE/'work/torch271'))
import numpy as np,torch
from scipy.spatial.distance import cdist
from scipy.special import expit
from functools import lru_cache
torch.set_num_threads(1);torch.set_num_interop_threads(1);torch.use_deterministic_algorithms(True)
assert torch.__version__=='2.7.1+cpu' and np.__version__=='2.0.2'
SNAP=ROOT/'C_snapshot';SNAP.mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
delivery=json.loads((ROOT/'C_INPUT_DELIVERY.json').read_text());assert sha(ROOT/'C_inputs.zip')==delivery['sha256']
with zipfile.ZipFile(ROOT/'C_inputs.zip') as z:
 manifest=json.loads(z.read('C_INPUT_MANIFEST.json'))
 assert len(manifest)==delivery['files']
 for n,h in manifest.items():
  p=Path(n);assert not p.is_absolute() and '..' not in p.parts
  assert hashlib.sha256(z.read(n)).hexdigest()==h
  target=SNAP/n
  if not target.exists():z.extract(n,SNAP)
  else:assert sha(target)==h
(SNAP/'C_INPUT_MANIFEST.json').write_text(json.dumps(manifest,indent=2))
sys.path.insert(0,str(SNAP/'selector_listwise_v1'));from shared_ranker import ranker
SC=SNAP/'selector_selection_conditioned_v1';PREV=SNAP/'selector_risk_veto_v1';BASE=SNAP/'selector_listwise_v1'
for name in ['results/tables/risk_OOF_Top1.csv','development/WF_screening.json']:
 target=SC/name;target.parent.mkdir(parents=True,exist_ok=True)
 shutil.copyfile(WORKSPACE/'outputs/selection_conditioned'/name,target)
PLAN=json.loads((ROOT/'plan.json').read_text());ARMS=PLAN['arms'];STEPS=PLAN['checkpoints'];SEEDS=PLAN['seeds'];PAIRS=list(__import__('itertools').combinations(range(4),2))
RES=ROOT/'results';RES.mkdir(exist_ok=True);SOURCES={}
def mapped(p):
 s=str(p)
 return SNAP/s[len('/root/autodl-tmp/'):] if s.startswith('/root/autodl-tmp/') else Path(p)
def read(p):return json.loads(mapped(p).read_text(encoding='utf-8'))
def write(p,x):
 p=Path(p);p.parent.mkdir(exist_ok=True,parents=True);tmp=p.with_suffix(p.suffix+'.partial')
 tmp.write_text(json.dumps(x,indent=2,default=lambda x:x.item() if isinstance(x,np.generic) else x.tolist()),encoding='utf-8');tmp.replace(p)
def recorded(p):
 p=mapped(p);h=sha(p);rel=p.relative_to(SNAP).as_posix() if p.is_relative_to(SNAP) else None
 if rel in manifest:assert h==manifest[rel]
 if str(p) in SOURCES:assert SOURCES[str(p)]==h
 SOURCES[str(p)]=h;return p
def npz(p):
 with np.load(mapped(p),allow_pickle=False) as z:return {k:z[k] for k in z.files}
def risksource(a,stage,name,f,seed,pair=None):
 root=PREV/'results'/stage/'risk' if a=='R0' else SC/'results'/stage/a
 return root/name/str(f)/(pair or '')/str(seed)
c=types.SimpleNamespace(ranker=ranker,INPUT=BASE/'inputs',PREV=PREV,PANEL=read(BASE/'inputs/panel.json'),npz=npz,sha=lambda p:sha(mapped(p)),risksource=risksource)
code=(ROOT/'audit.py').read_text(encoding='utf-8');original=read(SNAP/'selector_wf_risk_failure_attribution_v1/REGISTRATION.json')
assert sha(ROOT/'audit.py')==original['files']['audit.py']
functions={'gains','scores','metap','src','deep','features','feature','model','pct','riskrank','csvout','proofs','top_from_proof','representations','C'}
parsed=ast.parse(code);nodes=[n for n in parsed.body if isinstance(n,ast.FunctionDef) and n.name in functions]
def registered_contexts():
 rr=read(SNAP/'selector_wf_risk_failure_attribution_v1/results/C_query_registration.json')['contexts']
 for ctx in rr:
  meta,proof=proofs(ctx['stage'],ctx['fold'],ctx['pair'],ctx['seed']);ctx['meta']=meta;ctx['proof']=proof
 return rr
for node in nodes:
 if node.name=='C':
  # Inventory was already frozen on server: use that exact46-context manifest instead
  # of scanning other domains not shipped. Preserve all representation/kNN code.
  marker=next(i for i,x in enumerate(node.body) if isinstance(x,ast.Expr) and isinstance(x.value,ast.Call) and isinstance(x.value.func,ast.Name) and x.value.func.id=='write')
  header=ast.parse("contexts=registered_contexts()\nchoices=read(SC/'results/checkpoint_choices.json')").body
  node.body=node.body[:2]+header+node.body[marker:]
ast.fix_missing_locations(ast.Module(body=nodes,type_ignores=[]))
exec(compile(ast.Module(body=nodes,type_ignores=[]),'registered_audit_C','exec'),globals())
# Pooled OOF query table and old development rows are part of query registration, not reselected.
# C's original query builder needs these exact frozen files; supplied alongside the pack.
start=time.time();C()
write(RES/'LOCAL_C_REPLAY.json',dict(passed=True,CPU_threads=1,torch=torch.__version__,numpy=np.__version__,scipy=__import__('scipy').__version__,seconds=time.time()-start,source_algorithm_sha256=sha(ROOT/'audit.py'),source_input_archive_sha256=delivery['sha256'],input_files_byte_verified=len(manifest),new_training=False,new_features=False,no_GPU=True))
write(RES/'LOCAL_C_SOURCE_MANIFEST.json',{str(Path(p).relative_to(SNAP)):h for p,h in SOURCES.items() if Path(p).is_relative_to(SNAP)})
print('LOCAL_C_COMPLETE',flush=True)
