"""CL1218, development only. Run from T5 with python -I -B <script>."""
import csv, math, sys, hashlib, json, importlib.util
from pathlib import Path
from collections import defaultdict, Counter
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
assert ROOT==Path.cwd() and not sys.flags.optimize
PINS=[["cl1218_autobot_dev_scene_groups/LOCK_CL1218_DEV_GROUPS.md","cdafaf387d13dbe4e17263d9224170ab9e375937623de71e131726d23fbe45f4"],["cl1218_autobot_dev_scene_groups/CLAIMS_LOCK_CL1218_DEV_GROUPS.txt","6b7d891c1e3d7ee5b76847166bf9fec023a2affcd175cf4a9412fc04db346f43"],["cl131_post_seed2_tools/phase_b/ssh_log/9008_10.4.42.241/stdout.txt","81df57e03ddbc089b5c5a7cb581357d8a32fbe5034a39dabe7827d350b2a1852"],["cl224_policy_label_variants/v1_2/code/inputs/stat_inference.py","f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df"],["cl894_preread_resolution_check/exec/preread_resolution.py","55805c2e72b11ce01a4cd48d49d7e6536678b6dd542b378eda09fbe77eb11e5d"],["cl259_direction_prior_selection_controls/results/real/out/PER_WINDOW_s20261006.csv","c8f7b5d6662fb666963ab8eaeb1c34429975c009136ef3ad60d7a4d154bd5b15"],["cl259_direction_prior_selection_controls/results/real/out/PER_WINDOW_s20261007.csv","a6c09657bf82675dd78f80c88d6992e273c2baa5ba1063132a39b84f4d8bf025"],["cl259_direction_prior_selection_controls/results/real/out/PER_WINDOW_s20261008.csv","9f40002edc5b052acd06bd52d6d9477108cf9eed86279fedd3dc121613c5a6f5"],["cl259_direction_prior_selection_controls/results/real/out/SUMMARY.json","937d30047be19ca1a91f6667b22bad515cd0ce3e533841651dec1338ad50361b"]]
paths=[ROOT/p for p,h in PINS]
for path,(_,h) in zip(paths,PINS):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==h,path
assert 'RESULT: PASS' in paths[1].read_text('utf8')
spec=importlib.util.spec_from_file_location('main_band',paths[3])
si=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=si
spec.loader.exec_module(si)
key='K6: S(F0) - N6(F0)'
seeds=[20261006,20261007,20261008]
B=10000
seed=20261021
inp=[json.loads(x) for x in paths[2].read_text('utf8').splitlines() if x.startswith('[')]
assert len(inp)==len(set(x[0] for x in inp))==2915
wid,day,rec,city,L,speed,K=zip(*inp)
L,speed,K=map(np.asarray,[L,speed,K])
assert sorted(K)[971]==4 and sorted(K)[1943]==9
g=np.digitize(K,[5,10])
assert list(np.bincount(g))==[1100,910,905]
C=dict(zip(day,city))
assert len(set(zip(day,city)))==len(C)==40 and len(set(zip(rec,day)))==len(set(rec))==146
cities=sorted(set(city))
assert len(cities)==5
recs=defaultdict(lambda:defaultdict(list))
for i,(d,r) in enumerate(zip(day,rec)):recs[d][r].append(i)
days=sorted(C,key=lambda d:(C[d],d))
ids=set(wid)
def read_dev(p):
    values={}
    with p.open(encoding='utf8',newline='') as f:
        for a in csv.DictReader(f):
            w=a['window_id']
            assert w not in values
            values[w]=float(a['total|N6|F0'])-float(a['total|S|F0'])
    assert set(values)==ids
    return [values[w] for w in wid]
E=np.array([read_dev(p) for p in paths[5:8]]).T
assert np.isfinite(E).all()
assert np.all(E[L==0]==0),('unexpected L0',np.count_nonzero(E[L==0]))
def mean(x):
    x=list(x)
    return math.fsum(x)/len(x)
def band(data,require=False):
    q=si.analyze_effect([dict(city=C[d],vehicle_day=d,B=1.,D=float(v)) for d,v in data.items()],
                        replicates=B,seed=seed,expected_cities=cities)
    if require: assert q['usable'],q
    return dict(E=[q['ci_low'],q['ci_high']] if q['usable'] else None,
                reasons=q['reasons'],index=q.get('bootstrap_index_sha256'))
def neg(v):return None if v is None else [-v[1],-v[0]]
def build(keep):
    blocks={}
    for d in days:
        a=[np.asarray([i for i in recs[d][r] if keep[i]],int) for r in sorted(recs[d])]
        if any(len(t)>0 for t in a):blocks[d]=[t for t in a if len(t)]
    assert len(blocks)>=5 and keep.sum()>=30
    w=np.zeros(len(wid))
    for d,a in blocks.items():
        for t in a:w[t]=1./(len(blocks)*len(a)*len(t))
    assert abs(w.sum()-1)<1e-12
    ds={d:[mean(mean(E[t,j]) for t in a) for j in range(3)] for d,a in blocks.items()}
    byseed=[{d:v[j] for d,v in ds.items()} for j in range(3)]
    return w,byseed+[{d:mean(v) for d,v in ds.items()}]
base,full=build(np.ones(len(wid),bool))
ref=json.loads(paths[8].read_text('utf8'))['results']
replay=[]
for j,x in enumerate(full):
    q=band(x,True)
    target=(ref['systems'][str(seeds[j])] if j<3 else ref['average'])['pairs'][key]['1_U']
    obs=[-mean(x.values())]+neg(q['E'])
    want=[target['value'],target['band']['low'],target['band']['high']]
    err=max(abs(a-b) for a,b in zip(obs,want))
    assert err<=1e-9 and q['index']==target['band']['bootstrap_index_sha256'],(obs,want,err)
    replay.append(dict(G=obs,index=q['index'],max_abs_diff=err))
print('K6 replay',replay[-1])
Y=np.array([mean(t) for t in E])
result=[]
series=[]
for k in range(3):
    keep=g==k
    w,a=build(keep)
    u=a[-1]
    series.append(u)
    p=math.fsum(w[L>0])
    mu=mean(u.values())
    opp=math.fsum((w*Y)[L>0])/p if p else None
    assert abs(mu-(p*opp if p else 0))<1e-10
    ci=band(u)
    stats=dict(group=k,windows=int(keep.sum()),recordings=len({rec[i] for i in np.where(keep)[0]}),
        days=len(u),opportunities=int((keep&(L>0)).sum()),p=p,conditional_E=opp,
        E=mu,G=-mu,E_seed=[mean(b.values()) for b in a[:3]],day=ci,day_G=neg(ci['E']),
        mass=math.fsum(base[keep]),contribution=math.fsum((base*Y)[keep]),
        L_counts=np.bincount(np.digitize(L[keep],[1,27,53]),minlength=4).tolist(),
        speed_counts=np.bincount(np.digitize(speed[keep],[.5,5]),minlength=3).tolist())
    result.append(stats)
assert abs(math.fsum(v['contribution'] for v in result)+replay[-1]['G'][0])<1.e-9
# Simultaneous resampling: a day is drawn within a city, then each copy draws that day's recordings.
# An empty cell for a recording does not count as a zero. No window sampling.
sizes=Counter(C.values())
bundle=si.make_index_bundle(dict(sizes),B,seed)
assert bundle.sha256==replay[-1]['index']
rng=np.random.Generator(np.random.PCG64(seed))
for c in bundle.cities:
    n=sizes[c]
    assert np.array_equal(bundle.indices[c],rng.integers(0,n,size=(B,n),dtype=np.int32))
total=np.zeros((B,3))
counts=np.zeros_like(total)
for c in bundle.cities:
    for j,d in enumerate([x for x in days if C[x]==c]):
        mat=[]
        for r in sorted(recs[d]):
            t=np.asarray(recs[d][r])
            mat.append([mean(Y[t[g[t]==k]]) if np.any(g[t]==k) else np.nan for k in range(3)])
        mat=np.asarray(mat)
        ii=np.where(bundle.indices[c]==j)[0]
        picks=rng.integers(0,len(mat),size=(len(ii),len(mat)),dtype=np.int32)
        v=mat[picks]
        cnt=np.isfinite(v).sum(axis=1)
        np.add.at(total,ii,np.nansum(v,axis=1)/np.maximum(cnt,1))
        np.add.at(counts,ii,cnt>0)
draw=np.divide(total,counts,out=np.full_like(total,np.nan),where=counts>0)
def percentile(x):
    bad=int((~np.isfinite(x)).sum())
    ci=None if bad else np.quantile(x,[.00625,.99375],method='linear').tolist()
    return dict(E=ci,G=neg(ci),invalid=bad)
for k in range(3):
    result[k]['nested']=percentile(draw[:,k])
common=sorted(set(series[0])&set(series[2]))
cc=[sum(bool(d in common and z==k) for z,d in zip(g,day)) for k in (0,2)]
assert len(common)>=5 and min(cc)>=30
cd={d:series[2][d]-series[0][d] for d in common}
delta=dict(E=result[2]['E']-result[0]['E'],nested=percentile(draw[:,2]-draw[:,0]),
           E_seeds=[b-a for a,b in zip(result[0]['E_seed'],result[2]['E_seed'])],
           paired_days=len(common),paired_windows=cc,paired_E=mean(cd.values()),paired_day_band=band(cd))
out=dict(python=sys.version.split()[0],numpy=np.__version__,radius_m=30,cuts=[4,9],replicates=B,seed=seed,
    hashes=PINS,script=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),replay=replay,groups=result,delta=delta)
with Path(__file__).with_suffix('.json').open('x',encoding='utf8') as f:
    json.dump(out,f,ensure_ascii=False,allow_nan=False,indent=2)
print(json.dumps(dict(groups=result,delta=delta),ensure_ascii=True))
