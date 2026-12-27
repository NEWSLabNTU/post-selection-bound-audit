#!/bin/bash
set -eu
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
nice -n 15 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import csv,json,hashlib,math,sys,io
from pathlib import Path
from collections import Counter
import numpy as np
sha=lambda x:hashlib.sha256(x).hexdigest()
R=Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root')
cfg=Path('/home/thsxw/cl131/cl1005_multiobj/womd/cfg_v4/config_real.json')
H=Path('/mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_HISTORY.csv')
W=Path('/mnt/evo/thsxw/cl436_a_dev35_02/inputs/census/stage0/windows.jsonl')
C=Path('/mnt/evo/thsxw/womd_eval/formal_v1/cache')
def checked(path,pin):
    assert not path.is_symlink()
    data=path.read_bytes()
    assert sha(data)==pin
    return data
def loadp(q,expected):
    assert q[0]==str(expected)
    return checked(expected,q[1])
def unique(rows,key):
    t={r[key]:r for r in rows}
    assert len(t)==len(rows)
    return t
def cached(root,r,ext):
    f=root/r[ext+'_file']
    assert f.resolve().is_relative_to(root.resolve()) and not f.is_symlink()
    return checked(f,r[ext+'_sha256'])
def geom(root,r,z=None):
    m=json.loads(cached(root,r,'meta'))
    if z is not None:
        assert m['scenario_id']==z['scenario_id'] and m['future_zero']
    keys=m['slot_ids']+m['cand_ids']
    ids=[str(i) for i in keys if i is not None]
    assert len(ids)==len(set(ids))==int(m['N_w'])+1 and len(m['cand_ids'])==int(m['L_w'])
    assert ids[0]==str(m['sdc_id'] if z is None else z['sdc_id'])
    with np.load(io.BytesIO(cached(root,r,'npz')),allow_pickle=False) as f:
        X=np.concatenate([f[v+'obj_trajs'][:,20,:9] for v in ('s0_','cand_')])
        V=np.concatenate([f[v+'obj_trajs_mask'][:,20] for v in ('s0_','cand_')]).astype(bool)
    assert len(keys)==len(X)==len(V) and V[0] and np.isfinite(X[V]).all() and np.isin(X[V,6],[0,1]).all()
    def norm(t):
        xy=X[:,:2].astype(t)
        return np.linalg.norm(xy-xy[0],axis=1)
    D32,D64=norm(np.float32),norm(np.float64)
    return {str(k):(float(D32[i]),float(D64[i])) for i,k in enumerate(keys) if i and k is not None and V[i] and X[i,6]==1}
def binof(k):return int(k>=5)+int(k>=10)
def measure(tag,pairs):
    bins=Counter()
    near=Counter()
    zcount=0
    for k32,k64,t in pairs:
        a,b=binof(k32),binof(k64)
        bins[a,b]+=1
        zcount+=k32!=k64
        for u,v in t:
            if abs(v-30)<=.001:near[int(u<=30),int(v<=30),a,b]+=1
    print(tag,'number',len(pairs),'K_changes',zcount,'bins32_64',sorted(bins.items()),'near32_64_bin32_64',sorted(near.items()),'near_n',sum(near.values()),flush=True)
p=json.loads(checked(cfg,'071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77'))['products']
fids=json.loads(loadp(p['final_ids'],R/'seed/20261006/FINAL_IDS.json'))
ir=json.loads(loadp(p['index_receipt'],R/'shared/INDEX_RECEIPT.json'))
ids=fids['ids']
n=len(ids)
assert n==len(set(ids))==ir['n']==fids['n'] and sha(json.dumps(ids,ensure_ascii=False,separators=(',',':')).encode())==ir['ordered_ids_sha256']==fids['ordered_ids_sha256']
assert ir['shape']==[20000,n]
print('IDENTITY',n,ir['matrix_sha256_int64_le_c'],ir['ordered_ids_sha256'],np.__version__,flush=True)
def lines(file,h):return [json.loads(r) for r in checked(file,h).splitlines()]
zlist=lines(W,'968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac')
census=unique(zlist,'scenario_id')
index=unique(lines(C/'WINDOWS.jsonl','cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'),'scenario_id')
hist=unique(list(csv.DictReader(io.StringIO(checked(H,'2decaf62a49f8b8423cf1df393949c3eba86bec21c39a814a0d86eb8a7dff792').decode()))),'scenario_id')
print('inputs',len(census),len(index),len(hist),flush=True)
assert len(census)==5867 and set(ids)<=set(census)&set(index)&set(hist)
wpairs=[]
for w in ids:
    z=census[w]
    obs=z['context']+z['outside']
    assert len(obs)==z['N']==int(float(hist[w]['N_w'])) and z['L']==len(z['outside'])==int(float(hist[w]['L_w']))
    keys={str(r['track_id']) for r in obs}
    assert len(keys)==len(obs) and str(z['sdc_id']) not in keys
    for r in obs:
        d=r['current_distance']
        assert type(r['current_valid']) is bool and (math.isfinite(d) and d>=0 if r['current_valid'] else d is None)
    dist={str(r['track_id']):r['current_distance'] for r in obs if r['object_type']=='VEHICLE' and r['current_valid']}
    k=sum(v<=30 for v in dist.values())
    near={k:v for k,v in dist.items() if abs(v-30)<=.001}
    if near:
        q=geom(C,index[w],z)
        assert q.keys()==dist.keys()
        assert all(abs(q[i][1]-dist[i])<=1e-5 for i in dist)
        assert all((q[i][0]<=30)==(dist[i]<=30) for i in dist if i not in near)
        trip=[(q[i][0],v) for i,v in near.items()]
        wpairs.append((sum(u<=30 for u,v in q.values()),k,trip))
    else:wpairs.append((k,k,[]))
measure('WOMD',wpairs)
speed=np.array([float(hist[w]['v0']) for w in ids])
L=np.array([census[w]['L'] for w in ids])
K=np.array([v for u,v,t in wpairs])
K32=np.array([u for u,v,t in wpairs])
assert np.isfinite(speed).all() and (speed>=0).all()
print('GROUPS',np.bincount(np.digitize(K,[5,10])),np.bincount(np.digitize(K32,[5,10])),flush=True)
# CL1218 fixed transformations and CL436 scene resampling.
assert np.array_equal(K,K32)
g=np.digitize(K,[5,10])
def mean(x):
    x=list(x)
    return math.fsum(x)/len(x)
def neg(v):return None if v is None else [-v[1],-v[0]]
def percentile(x):
    bad=int((~np.isfinite(x)).sum())
    ci=None if bad else np.quantile(x,[.00625,.99375],method='linear').tolist()
    return dict(E=ci,G=neg(ci),invalid=bad)

seeds=[20261006,20261007,20261008]
B=10000
seed=20261021

MATRIX_SEED=20261115
PREFIX_ROWS, TOTAL_ROWS = 2000, 20000
EXTRA_ROWS=TOTAL_ROWS-PREFIX_ROWS
LEVEL={'A95':(.025,.975),'AF':(.05/6,1-.05/6)}
class Stop(Exception):pass
CHUNK = 500


# ------------------------------------------------------------------------------------------------ matrix
def build_matrix(n):
    if n <= 0:
        raise Stop('empty_final_set', 'n=0')
    rng = np.random.Generator(np.random.PCG64(MATRIX_SEED))
    first = rng.integers(0, n, size=(PREFIX_ROWS, n))
    rest = rng.integers(0, n, size=(EXTRA_ROWS, n))
    M = np.concatenate((first, rest), axis=0).astype('<i8', copy=False)
    return np.ascontiguousarray(M)

class Draws:
    """Weighted sums over the shared rows. X: (n, K) float array, NaN = undefined (excluded from that draw's support)."""

    def __init__(self, M):
        self.M = np.asarray(M)
        self.R, self.n = self.M.shape

    def counts(self, r0, r1):
        n = self.n
        rows = self.M[r0:r1]
        off = (np.arange(len(rows), dtype=np.int64) * n)[:, None]
        return np.bincount((rows + off).ravel(), minlength=len(rows) * n).reshape(len(rows), n).astype(np.float64)

    def sums(self, X, rows=TOTAL_ROWS):
        """Returns (S, N): (rows, K) weighted sum of finite values and the multiplicity count of finite values."""
        X = np.asarray(X, dtype=np.float64)
        if X.ndim == 1:
            X = X[:, None]
        fin = np.isfinite(X)
        V = np.where(fin, X, 0.0)
        F = fin.astype(np.float64)
        S = np.empty((rows, X.shape[1]))
        N = np.empty((rows, X.shape[1]))
        for r0 in range(0, rows, CHUNK):
            r1 = min(rows, r0 + CHUNK)
            C = self.counts(r0, r1)
            S[r0:r1] = C @ V
            N[r0:r1] = C @ F
        return S, N

def strict_band(draws, level):
    """Addendum rule: any undefined required draw -> band NA (None, reason). Otherwise linear numpy.quantile."""
    d = np.asarray(draws, dtype=np.float64)
    bad = int((~np.isfinite(d)).sum())
    if bad:
        return None, bad
    lo, hi = LEVEL[level]
    q = np.quantile(d, [lo, hi])
    return [float(q[0]), float(q[1])], 0

assert n==5858 and list(np.bincount(g))==[1686,1954,2218] and min(np.bincount(g))>=30
M=build_matrix(n)
assert sha(memoryview(M).cast('B'))==ir['matrix_sha256_int64_le_c']
print('INDEX_OK',M.shape,flush=True)
assert set(p['seeds'])==set(map(str,seeds))
gain=[]
for s in seeds:
    raw=loadp(p['seeds'][str(s)]['arm_gains'],R/'seed'/str(s)/'ARM_GAINS.csv')
    reader=csv.reader(io.StringIO(raw.decode('utf-8-sig')))
    hd=next(reader)
    take=[hd.index(col) for col in ['scenario_id','compact_ordinal','replaceable','N6_F0_total_mm','S_F0_total_mm']]
    acc=[]
    for i,row in enumerate(reader):
        w,order,opp,N6,S=[row[j] for j in take]
        assert w==ids[i] and int(order)==i
        assert int(opp)==int(L[i]>0)
        acc.append(float(N6)-float(S))
    assert len(acc)==n
    gain.append(acc)
E=np.array(gain).T
assert np.isfinite(E).all()
assert np.all(E[L==0]==0),('unexpected L0',np.count_nonzero(E[L==0]))

Y=np.array([mean(t) for t in E])

def bands(M,main):
    mat=np.column_stack([np.where(g==k,Y,np.nan) for k in range(3)]+[Y])
    sm,ct=Draws(M).sums(mat,len(M))
    est=np.divide(sm,ct,out=np.full_like(sm,np.nan),where=ct>0)
    values=list(est.T)+[est[:,2]-est[:,0]]
    if main:return [{q:strict_band(x,q) for q in ('A95','AF')} for x in values]
    return [percentile(x) for x in values]
base=bands(M,True)
del M
rng=np.random.Generator(np.random.PCG64(seed))
extra=bands(rng.integers(0,n,size=(B,n)),False)
def summarize(x):
    result=[]
    for k in range(4):
        keep=g==k if k<3 else np.ones(n,bool)
        cnt=int(keep.sum())
        opp=keep&(L>0)
        nopp=int(opp.sum())
        assert cnt>=30 and nopp>4
        w=np.ones(n)/cnt
        p=math.fsum(w[opp])
        mu=mean(x[keep])
        conditional=math.fsum((w*x)[opp])/p
        product=p*conditional
        share=cnt/n
        contribution=math.fsum(x[keep])/n
        assert abs(product-mu)<1.e-10 and abs(contribution-share*mu)<1.e-10
        result.append(dict(count=cnt,opp=nopp,p=p,conditional=conditional,product=product,E=mu,G=-mu,mass=share,contribution=contribution))
    res=math.fsum(a['contribution'] for a in result[:3])-result[3]['E']
    assert abs(res)<1e-9
    return dict(rows=result,residual=res,high_low=result[2]['E']-result[0]['E'])
overview=[summarize(x) for x in [*E.T,Y]]
orig=np.mean(-E,axis=1)
assert abs(mean(orig)-overview[-1]['rows'][3]['G'])<=1e-9
mix=[]
for k in range(3):
    keep=g==k
    mix.append(dict(L_counts=np.bincount(np.digitize(L[keep],[1,27,53]),minlength=4).tolist(),
        speed_counts=np.bincount(np.digitize(speed[keep],[.5,5]),minlength=3).tolist()))
print('CL1231',json.dumps(dict(summary=overview,primary=base,secondary=extra,composition=mix),allow_nan=False))
PY
