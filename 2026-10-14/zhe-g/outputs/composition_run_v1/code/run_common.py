import os,sys,json,csv,gzip,hashlib,time,io,importlib.util
from pathlib import Path
import numpy as np
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
BASE=Path('/root/autodl-tmp'); SRC=BASE/'data_size_learning_curve_v1'; GROOT=BASE/'matching_subset_v1'; HROOT=BASE/'h_run_v1'
EXPECT={'SF':dict(K=18,W=195,C=1581,P=28458,verify=395,formal=57111),'WF':dict(K=19,W=192,C=1516,P=28804,verify=392,formal=57800)}
FIELDS=['seq','stage','ftype','sid','rec','group_id','donor_row_id','o_rank','i_rank','J_top1','J_minADE6','seconds']
def check(c,m):
    if not c: raise RuntimeError('CHECK FAILED: '+m)
def utc():return time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def write(rel,x,replace=False):
    p=ROOT/rel; check(str(p.resolve()).startswith(str(ROOT.resolve())+os.sep),'write outside stage')
    if not replace:check(not p.exists(),'output already exists '+rel)
    p.parent.mkdir(parents=True,exist_ok=True); tmp=p.with_name(p.name+'.partial')
    tmp.write_text(json.dumps(x,ensure_ascii=False,indent=1,allow_nan=False),encoding='utf8');tmp.replace(p)
def loadcopy(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/'reference'/(name+'.py'))
    m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m
def table(m,name):
    p=GROOT/'tables'/f'{name}_{m}_main.csv.gz'
    with gzip.open(p,'rt',encoding='utf8') as f:return list(csv.DictReader(f))
def loadG(m):
    donors=table(m,'donors'); pairs=table(m,'pairs')
    with gzip.open(GROOT/'tables'/f'sidecar_{m}_main.json.gz','rt',encoding='utf8') as f:side=json.load(f)
    e=EXPECT[m]; check(len(donors)==len(side)==e['C'] and len(pairs)==e['P'],'G row counts '+m)
    by={}
    for row in pairs:by.setdefault(row['window_id'],[]).append(row)
    check(len(by)==e['W'],'G windows '+m)
    return donors,pairs,side,by
def frozen():
    f=json.loads((ROOT/'FREEZE.json').read_text())
    for p,h in f['files'].items():check(sha(ROOT/p)==h,'frozen file changed '+p)
    return f
def disk():check(os.statvfs(str(ROOT)).f_bavail*os.statvfs(str(ROOT)).f_frsize>=1<<30,'disk below1GB')
def arraybits(a,b):return np.ascontiguousarray(a).tobytes()==np.ascontiguousarray(b).tobytes()
def floatbits(a,b):return np.float64(a).tobytes()==np.float64(b).tobytes()
def assemble(a,K,o,inpos,donor4=None):
    check(0<=o<K<=inpos<len(a['pool']),'action indices')
    ranks=tuple(sorted((set(range(K))-{o})|{inpos})); tensor=np.concatenate([a['ego'][None],a['pool'][list(ranks)]])
    b=a
    if donor4 is not None:
        pool=a['pool'].copy();pool[inpos,:,:4]=donor4;b=dict(a,pool=pool)
        changed=np.concatenate([b['ego'][None],b['pool'][list(ranks)]])
        check(arraybits(tensor[:-1],changed[:-1]) and arraybits(tensor[-1,:,4:],changed[-1,:,4:]),'donor input altered frozen elements')
        check(arraybits(changed[-1,:,:4],donor4),'donor columns not preserved')
        check(b['matrix'] is a['matrix'] and b['ego'] is a['ego'],'map or ego replaced')
    check(tensor[-1].tobytes()==a['pool'][inpos].tobytes(),'incoming row order')
    keep=[0]+[j+1 for j in range(K) if j!=o]
    check(tensor[:-1].tobytes()==a['baseline_agents'][keep].tobytes(),'real input differs from S0 minus out')
    return b,ranks
