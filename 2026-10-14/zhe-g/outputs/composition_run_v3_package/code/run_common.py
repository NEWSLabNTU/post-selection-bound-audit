import os,sys,json,csv,gzip,hashlib,time,io,importlib.util
from pathlib import Path
import numpy as np
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
BASE=Path('/root/autodl-tmp'); SRC=BASE/'data_size_learning_curve_v1'; GROOT=BASE/'matching_subset_v1'; HROOT=BASE/'h_run_v1'
# r2 (review 2026-10-15): counts keyed by (model, role); swap counts from the frozen G tables (matching_subset_v1 report).
EXPECT={('SF','main'):dict(K=18,W=195,C=1581,P=28458,verify=395,formal=57111),('WF','main'):dict(K=19,W=192,C=1516,P=28804,verify=392,formal=57800),
        ('SF','swap'):dict(K=18,W=204,C=1554,P=27972,verify=404,formal=56148),('WF','swap'):dict(K=19,W=196,C=1424,P=27056,verify=396,formal=54308)}
G_MANIFEST_SHA256='70ced208dbfb5f40e260eb1f56d3c6333a02618a30473e14900870123964c75b'
# r3 (2026-10-15, after the composition_run_v2 stop): donor windows come from all 994 development windows, but H's
# inputs_manifest.json lists only H's target windows (SF 474, WF 459). Donor input hashes are therefore taken from the
# read manifests that matching_subset_v1 recorded while building G (994 windows x native.npz/complete.json per model).
# Both files are listed in matching_subset_v1/SHA256SUMS with these hashes; the local copy check was ALL_MATCH.
READ_MANIFEST_SHA256={'SF':'843672bd80c04dcf86196dc2b326394cb70b1bb312492e8d8c81890872da7f7a',
                      'WF':'84c260c5a610635105768b68cc5daa78c12edd7b504a1c3e26902d3f769d4037'}
DRYRUN_CODE=['code/forward.py','code/run_common.py','reference/hcommon.py','reference/h_data.py']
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
def table(m,name,role='main'):
    p=GROOT/'tables'/f'{name}_{m}_{role}.csv.gz'
    with gzip.open(p,'rt',encoding='utf8') as f:return list(csv.DictReader(f))
def checkG(m,role):
    """r2: registration 4.d is satisfied by the CPU-stage full re-check; bind to it by hash before any forward."""
    check(sha(GROOT/'tables'/'tables_sha256.txt')==G_MANIFEST_SHA256,'G manifest changed')
    v=json.loads((GROOT/'work'/'saved_tables_validation.json').read_text());check(v.get('status')=='passed' and role in v.get('roles',[]) and m in v.get('models',[]),'CPU-stage G validation missing')
    listed={}
    for line in (GROOT/'tables'/'tables_sha256.txt').read_text().splitlines():
        if line.strip():h,rel=line.split(None,1);listed[rel.strip()]=h
    for name in [f'donors_{m}_{role}.csv.gz',f'pairs_{m}_{role}.csv.gz',f'sidecar_{m}_{role}.json.gz',f'split_{m}.csv']:
        check(sha(GROOT/'tables'/name)==listed.get('tables/'+name),'G table hash differs '+name)
def loadG(m,role='main'):
    checkG(m,role)
    donors=table(m,'donors',role); pairs=table(m,'pairs',role)
    with gzip.open(GROOT/'tables'/f'sidecar_{m}_{role}.json.gz','rt',encoding='utf8') as f:side=json.load(f)
    check(all(int(d['row_id'])==n and d['role']==role for n,d in enumerate(donors)),'donor row order/role '+m+' '+role)
    e=EXPECT[(m,role)]; check(len(donors)==len(side)==e['C'] and len(pairs)==e['P'],'G row counts '+m)
    by={}
    for row in pairs:by.setdefault(row['window_id'],[]).append(row)
    check(len(by)==e['W'],'G windows '+m+' '+role)
    return donors,pairs,side,by
def read_manifest(m):
    """r3: path -> sha256 of every input matching_subset_v1 read for model m while building G (bound by hash)."""
    p=GROOT/'work'/f'read_{m}.json';check(sha(p)==READ_MANIFEST_SHA256[m],'G read manifest changed '+m)
    return {k:v['sha256'] for k,v in json.loads(p.read_text()).items()}
def winfile(m,sid,name):return str(SRC/'data'/m/sid/name)
def coverage(m,donors,by,hman,gread,mapidx):
    """r3: before any forward, every file this model x role will read must be listed with a hash.
    Targets: native.npz, gains.npz, complete.json in H's manifest and the window in H's action map.
    Donors: native.npz and complete.json in the G read manifest. Where both manifests list a file they must agree."""
    both=[p for p in gread if p in hman]
    check(len(both)>0 and all(gread[p]==hman[p] for p in both),'H and G input manifests disagree '+m)
    for sid in by:
        check(sid in mapidx,'target not in H action map '+sid)
        for f in ('native.npz','gains.npz','complete.json'):check(winfile(m,sid,f) in hman,'target input not in H manifest '+sid+'/'+f)
    dw=sorted({d['d_window_id'] for d in donors})
    for sid in dw:
        for f in ('native.npz','complete.json'):check(winfile(m,sid,f) in gread,'donor input not in G read manifest '+sid+'/'+f)
    return dict(target_windows=len(by),donor_windows=len(dw),donor_windows_outside_H=sum(winfile(m,s,'native.npz') not in hman for s in dw),manifests_overlap_agree=len(both))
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
