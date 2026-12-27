"""Run after replay.py passes. All data outputs are post hoc explorations."""
import replay as rp
from replay import np,sys,math,hashlib,json,Path,D
import inspect
def analyze(K,X,day=None,city=None):
    from statistics import NormalDist
    n=len(X)
    Y=np.c_[X,X.mean(1)]
    assert Y.shape==(n,4) and K.shape==(n,3)
    B=10000
    spec=[]
    cols=[]
    def add(a):
        j=len(cols)
        cols.extend(a.T)
        return slice(j,len(cols))
    def cell(mask):
        return add(np.c_[mask,mask[:,None]*Y])
    allidx=cell(np.ones(n,bool))
    for j,radius in enumerate([30,15,50]):
        k=K[:,j]
        c=np.quantile(k,[1/3,2/3],method='inverted_cdf').astype(int)+1
        cuts=[('original',[5,10])]
        if j==0: cuts.extend([('lower',[3,8]),('higher',[7,13])])
        cuts.append(('thirds',c.tolist()))
        for name,cut in cuts:
            g=np.digitize(k,cut)
            spec.append((radius,name,cut,g,[cell(g==a) for a in range(3)]))
    slope=[add(np.c_[x,x*x,x[:,None]*Y]) for x in K.T]
    curve=[]
    for binno in range(7):
        keep=np.minimum(K[:,0]//3,6)==binno
        curve.append((keep,cell(keep)))
    mat=np.array(cols,dtype=float).T.copy()
    def draws(cluster):
        rng=np.random.Generator(np.random.PCG64(20261216 if cluster else 20261215))
        data=mat
        if cluster:
            days=sorted(set(day))
            data=np.array([mat[day==d].sum(0) for d in days])
            strata=[np.array([i for i,d in enumerate(days) if d in set(day[city==v])]) for v in sorted(set(city))]
            assert sum(map(len,strata))==len(data)
        else:strata=[np.arange(n)]
        m=len(data)
        sim=np.empty((B+1,mat.shape[1]))
        sim[0]=mat.sum(0)
        for i in range(0,B,200):
            idx=np.column_stack([a[rng.integers(len(a),size=(200,len(a)))] for a in strata])
            counts=np.bincount((np.arange(200)[:,None]*m+idx).ravel(),minlength=200*m).reshape(200,m)
            sim[i+1:i+201]=counts@data
        return sim
    def descr(y):
        q=np.quantile(y,[.05,.25,.5,.75,.95],axis=0)
        return dict(n=len(y),mean=y.mean(0).tolist(),sd=y.std(0,ddof=1).tolist(),q=q.tolist(),
                    gap=(y.mean(0)-q[2]).tolist(),negative=(y<0).mean(0).tolist(),tie=(y==0).mean(0).tolist())
    def estimate(v):
        assert v.shape==(B+1,4)
        invalid=int((~np.isfinite(v[1:]).all(1)).sum())
        return dict(point=v[0].tolist() if np.isfinite(v[0]).all() else None,
           ci=None if invalid else np.quantile(v[1:],[.025,.975],axis=0).T.tolist(),invalid=invalid)
    def view(cluster):
        a=draws(cluster)
        def est(s):
            z=a[:,s]
            return np.divide(z[:,1:],z[:,0,None],out=np.full((len(z),4),np.nan),where=z[:,0,None]>0)
        full=est(allidx)
        nobs=a[:,0,None]
        out=dict(main=estimate(full),slopes=[],groups=[],curve=[])
        for s in slope:
            z=a[:,s]
            den=z[:,1,None]-z[:,0,None]**2/nobs
            num=z[:,2:]-z[:,0,None]*full
            out['slopes'].append(estimate(np.divide(num,den,out=np.full_like(num,np.nan),where=den>0)))
        for j,(rad,name,cut,g,ss) in enumerate(spec):
            sizes=np.bincount(g,minlength=3)
            means=[est(s) for s in ss]
            t=dict(radius=rad,name=name,starts=cut,n=sizes.tolist(),
                bins=[estimate(m) if cnt>=30 else None for cnt,m in zip(sizes,means)])
            if min(sizes[0],sizes[2])>=30:
                diff=means[2]-means[0]
                t.update(high_low=estimate(diff),low_high=estimate(-diff))
            if j==0:
                t['hump']=estimate(means[1]-(means[2]+means[0])/2)
                if cluster: se=diff[1:].std(0,ddof=1)
                else: se=np.sqrt(sum(Y[g==l].var(0,ddof=1)/sizes[l] for l in (0,2)))
                t['se']=se.tolist()
                t['mde']=(se*(NormalDist().inv_cdf(.975)+NormalDist().inv_cdf(.8))).tolist()
            out['groups'].append(t)
        for keep,s in curve:
            out['curve'].append(dict(n=int(keep.sum()),k=float(K[keep,0].mean()) if keep.any() else None,
                                     value=estimate(est(s)) if keep.sum()>=30 else None))
        return out
    groups=spec[0][3]
    out=dict(n=n,numpy=np.__version__,python=sys.version.split()[0],dist=[descr(Y[groups==a]) for a in range(3)],
             window=view(False),range=[[int(k.min()),int(k.max())] for k in K.T])
    if day is not None:out['day']=view(True)
    return out

history="""
# Historical object arrays only. No labels or future trajectory keys.
idx=next(p for p in pins if p.endswith('WINDOWS.jsonl'))
root=Path(idx).parent
devK={}
for l in read(idx).splitlines():
    row=json.loads(l)
    def part(k):
        p=root/row[k+'_file']
        assert p.parent==root/'w' and not p.is_symlink()
        b=p.read_bytes()
        assert hashlib.sha256(b).hexdigest()==row[k+'_sha256']
        return b
    m=json.loads(part('meta'))
    w=m['window_id']
    assert row['window_id']==w and row['status']=='cached'
    ids=m['slot_ids']+m['cand_ids']
    keys=[x for x in ids if x is not None]
    assert ids[0]==m['sdc_id'] and len(keys)==len(set(keys))==1+int(m['N_w'])
    with np.load(io.BytesIO(part('npz')),allow_pickle=False) as f:
        x=np.concatenate([f[v+'obj_trajs'][:,20,:9] for v in ('s0_','cand_')])
        valid=np.concatenate([f[v+'obj_trajs_mask'][:,20] for v in ('s0_','cand_')]).astype(bool)
    assert len(x)==len(valid)==len(ids) and valid[0] and np.isfinite(x[valid]).all()
    keep=valid & (x[:,6]==1) & np.array([i>0 and k is not None for i,k in enumerate(ids)])
    ds=np.linalg.norm(x[keep,:2].astype(float)-x[0,:2],axis=1)
    key=hashlib.sha256(w.encode()).hexdigest()
    assert key not in devK
    devK[key]=[int((ds<=r).sum()) for r in [30,15,50]]
assert len(devK)==2915
K,X=womd([30,15,50])
print(json.dumps([devK,analyze(K,X)],allow_nan=False))
"""
def main():
    replay=(D/'REPLAY.json').read_bytes()
    prev=json.loads(replay)
    assert prev['status']=='PASS 8/8' and prev['lock']==rp.lock and prev['script']==rp.sha(Path(rp.__file__).read_bytes())
    for tag in ('dev','WOMD'):
        assert len(prev[tag]['checks'])==4 and all(c['error']<=1e-9 for c in prev[tag]['checks'])
    (devK,w),log=rp.run241(rp.common+inspect.getsource(analyze)+history)
    ids,d,r,c,k,X=rp.dev()
    K=np.array([devK[rp.sha(i.encode())] for i in ids])
    assert np.array_equal(K[:,0],k)
    dev=analyze(K,X,d,c)
    old=rp.olddev()[-1]
    dev['hier95']=np.quantile(np.c_[old,old[:,2]-old[:,0]],[.025,.975],axis=0).T.tolist()
    for tag,x in [('dev',dev),('WOMD',w)]:
        t=x['window']['groups'][0]
        for j in range(3):
            z=x['dist'][j]
            assert z['n']==t['n'][j] and np.max(abs(np.array(z['mean'])-t['bins'][j]['point']))<1e-9
            if tag=='WOMD':assert np.max(abs(np.array(z['mean'])-prev[tag]['means'][j]))<1e-9
        for j in range(3):
            k0=K[:,j] if tag=='dev' else None
            if k0 is not None:
                assert np.max(abs(np.polyfit(k0,X,1)[0]-x['window']['slopes'][j]['point'][:3]))<1e-9
        print(tag,t['low_high'],x['window']['slopes'][0])
    result=dict(scope='post hoc exploratory | not registered',lock=rp.lock,log=log,script=rp.sha(Path(__file__).read_bytes()),
        replay=rp.sha(replay),seeds=[20261006,20261007,20261008,'paired mean'],radii=[30,15,50],quantiles=[5,25,50,75,95],dev=dev,WOMD=w)
    with (D/'RESULTS.json').open('x',encoding='utf8') as f:json.dump(result,f,allow_nan=False,indent=2)
if __name__=='__main__':main()
