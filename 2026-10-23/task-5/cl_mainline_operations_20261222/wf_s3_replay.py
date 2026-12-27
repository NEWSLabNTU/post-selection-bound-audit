"""Local synthetic operational check only. Reads source and a pinned method configuration, no site or dataset."""
import runpy, sys, hashlib, json, types
from pathlib import Path
import numpy as np
T=Path(__file__).resolve().parents[1]
P=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22/integration.py'
def checked(path,h):
    b=(T/path).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    return b
checked(P,'9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311')
ctx=runpy.run_path(str(P))
def get(n,path,h):
    m=types.ModuleType(n)
    sys.modules[n]=m
    exec(compile(checked(path,h),str(path),'exec'),m.__dict__)
    return m
C=get('cl240_core','cl240_placebo_truth_and_round2/code/cl240_core.py','00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40')
R=get('cl474_core','cl474_projection_sign_deletion_minade6/code/cl474_core.py','5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945')
K=get('cl485_core','cl488_projection_sign_core/cl485_core.py','67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685')
A=get('wf_s3','cl1328_wf_origin/nuplan_s3_pc22/same_pass.py','15b3be6965d37044cacea57678629b0e29e21780dede164a5c1739034f91261e')
I=get('s3_iso','cl1330_keyan10/wf/approval22/addenda/s3_isolation22.py','6ab6288562b078ed1c7fecfa9259d3c095db7c0c1333878dbd7a6389ee8ace7f')
nos={int(s['system']):s['no'] for s in json.loads(checked('cl240_placebo_truth_and_round2/code/config_real.json','bdbf3f86ae9f74e472d03f67c4c3295a1a7cf517d2b1639f977fd58e192c73a5'))['seeds']}
assert list(nos.items())==[(20261006,1),(20261007,2),(20261008,3)]
print('SYNTHETIC; no true data; config mapping only',nos)
pk=ctx['packages']; ls=ctx['x'].ls
rows=ctx['rows']; n=len(rows)
v=pk[20261006]['private']['v0']
assert all(np.array_equal(v,p['private']['v0']) for p in pk.values())
led={s:pk[s]['windows'] for s in nos}
assert all(len(led[s])==n for s in nos)
rr={s:[dict(key=r['key'],vehicle_day=r['day'],L=r['excess'],window_id=w['window_id']) for r,w in zip(rows,led[s])] for s in nos}
h=A.Hook(K,rr,led,v,nos)
iso=I.IsolatedS3(h,h.finish)
obj=ctx['create'](ctx['metrics'],iso)
for i,r in enumerate(rows):
    pred={s:l.read_predictions(l.windows[i]) for s,l in ls.items()}
    obj.push(r['key'],pred,np.full((30,2),i/1000.),True,mask30=np.ones(30,bool))
out=obj.finish()
assert out==ctx['z'] and obj.next==n
print('host equal',n,'Hook state',h.state,len(h.data))
assert len(h.data)==n
def canon(x):
    return json.dumps(x,sort_keys=True,allow_nan=False,default=lambda v:v.item()).encode()
def digest(b):return hashlib.sha256(b).hexdigest()
def samebits(a,b):
    if isinstance(a,dict):
        assert set(a)==set(b)
        return sum(samebits(a[k],b[k]) for k in a)
    if isinstance(a,(list,tuple)):
        assert len(a)==len(b)
        return sum(samebits(x,y) for x,y in zip(a,b))
    if isinstance(a,(float,np.floating)):
        assert np.float64(a).tobytes()==np.float64(b).tobytes()
    else:assert a==b
    return 1
def ref(s):
    # CL474 run order and companion groups, using this synthetic ledger only.
    ix=sorted(range(n),key=lambda i:led[s][i]['window_id'].encode('utf8'))
    assert ix==h.order
    wids=[led[s][i]['window_id'] for i in ix]
    tiers=[C.speed_tier(v[i]) for i in ix]
    days=[rows[i]['day'] for i in ix]
    ts=[h.data[i][1][s] for i in ix]
    ys=np.stack([h.data[i][0] for i in ix])
    base=np.stack([t[0] for t,p in ts]); modes=np.array([np.argmax(p[0]) for t,p in ts])
    q=np.arange(n)
    j=C.ade_mm(base[q,modes],ys)
    best=R.best_mode(C.ade_mm(base,ys[:,None]),modes)
    dirs=dict(top1=R.unit(base[q,modes]-ys),min6=R.unit(base[q,best]-ys))
    groups={m:{g:R.Group() for g in ('delete','legal_delete','replace')} for m in ('top1','min6','fixed6')}
    pools=C.donor_pools(tiers,days,j,wids)
    snaps=hashlib.sha256()
    all_draws=[]
    for k,i in enumerate(ix):
        pool=pools[k]
        elig=[u for u in range(n) if u!=k and tiers[u]==tiers[k] and days[u]!=days[k] and j[u]>0]
        byrank=sorted(elig+[k],key=lambda u:(j[u],wids[u]))
        pos=byrank.index(k)
        select=sorted(elig,key=lambda u:(abs(byrank.index(u)-pos),byrank.index(u)))[:20]
        assert select==list(pool)
        rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261117,31,nos[s],k])))
        draw=pool[rng.integers(0,len(pool),size=20)] if len(pool) else np.array([],np.int64)
        snaps.update(draw.astype('<i8').tobytes())
        all_draws.append((k,draw,dirs))
        traj,p=ts[k]; motion,fields=R.window_fields(traj,p,ys[k],0)
        types_=np.array([a['kind'] for a in led[s][i]['actions']])
        masks=dict(delete=types_=='D',replace=types_=='R')
        if rows[i]['excess']>=1:masks['legal_delete']=masks['delete']
        for m,(d,delta,sw,direction) in fields.items():
            dd=dirs['top1' if m=='top1' else 'min6'][draw]
            alt=-1000.*np.einsum('mtk,rtk->mr',delta,dd)/30
            g=R.project(delta,direction)
            for grp,mask in masks.items():groups[m][grp].add(d[mask],g[mask],motion[mask],sw[mask],alt[mask])
    empty=sum(not len(p) for p in pools)
    ref_tables={m:{g:o.finish() for g,o in gs.items()} for m,gs in groups.items()}
    print('seed',s,'empty',empty,'draws',snaps.hexdigest())
    return empty,ref_tables,all_draws
refs={s:ref(s) for s in nos}
class Seed(K.Seed):
    # Only attach a read-only observer to the test, do not replace any calculation.
    def add(self,wid,traj,probs,y,kind,lw,donor_directions):
        s=tuple(nos)[len(log)//n]
        k,draw,dirs=refs[s][2][len(log)%n]
        for m in ('top1','min6'):assert np.array_equal(donor_directions[m],dirs[m][draw])
        log.append((s,k))
        return super().add(wid,traj,probs,y,kind,lw,donor_directions)
log=[]
orig=K.Seed
K.Seed=Seed
try:z=iso.finish()
finally:K.Seed=orig
print(z['status'],len(log),'aligned',z.get('site',{}).get('windows_aligned'))
assert z['status']=='S3_PRIVATE_ONLY' and not h.data and len(log)==3*n
for s in nos:
    p=z['seeds'][s]
    e,exp,_=refs[s]
    assert p['point']['empty_pool_windows']==e
    if e:
        # Empty-pool convention changes only donor cells per CL488. Check the remaining cells.
        import copy
        def omit(xx):
            x=copy.deepcopy(xx)
            for m in x.values():
                for g in m.values():
                    for dead in g['sign'].values():
                        for sub in dead.values():
                            for tab in sub.values():tab.pop('donor')
            return x
        count=samebits(omit(p['tables']),omit(exp))
    else: count=samebits(p['tables'],exp)
    print(s,'nine companion tables, compared scalars',count,'exclude empty donor fields',bool(e))
print('S3 synthetic digest',digest(canon(z)))
print('No real target transform validated. The adapter here is test glue, not a deployed source.')
