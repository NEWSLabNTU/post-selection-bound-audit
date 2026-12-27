"""Run after analyze.py. Additional post hoc diagnostics only."""
from replay import np,sys,math,json,Path,D,sha,pin,local,run241,common,dev
import inspect
def extra(X,k,L,v,day=None,city=None,rec=None):
    from itertools import permutations
    n=len(X)
    g=np.digitize(k,[5,10]); s=np.digitize(v,[.5,5])
    assert np.isfinite(v).all() and min(v)>=0 and np.all(X[L==0]==0)
    Y=np.c_[X,X.mean(1)]; opp=L>0
    def desc(m):
        a=Y[m]; z=len(a)//20
        if len(a)<30:return dict(n=len(a))
        return dict(n=len(a),mean=a.mean(0).tolist(),sd=a.std(0,ddof=1).tolist(),
             q=np.quantile(a,[.05,.25,.5,.75,.95],axis=0).tolist(),
             trim=np.sort(a,0)[z:len(a)-z].mean(0).tolist(),negative=(a<0).mean(0).tolist())
    bands=[g==j for j in range(3)]
    res=dict(all=[desc(m) for m in bands],opp=[desc(m&opp) for m in bands],
        speed=[[desc(m&(s==a)) for a in range(3)] for m in bands],
        speedopp=[[desc(m&opp&(s==a)) for a in range(3)] for m in bands])
    def bootstrap(cluster):
        rng=np.random.Generator(np.random.PCG64(20261216 if cluster else 20261215))
        mat=np.column_stack([np.c_[m&opp,Y*(m&opp)[:,None]] for m in bands])
        if cluster:
            days=sorted(set(day))
            mat=np.array([mat[day==d].sum(0) for d in days])
            strata=[np.array([i for i,d in enumerate(days) if d in set(day[city==a])]) for a in sorted(set(city))]
        else:strata=[np.arange(n)]
        N=len(mat); out=[]
        for i in range(50):
            idx=np.column_stack([a[rng.integers(len(a),size=(200,len(a)))] for a in strata])
            w=np.bincount((idx+np.arange(200)[:,None]*N).ravel(),minlength=200*N).reshape(200,N)
            t=(w@mat).reshape(200,3,5)
            out.extend(np.divide(t[:,:,1:],t[:,:,:1],out=np.full_like(t[:,:,1:],np.nan),where=t[:,:,:1]>0))
        a=np.array(out)
        def ci(x):return np.quantile(x,[.025,.975],axis=0).T.tolist() if np.isfinite(x).all() else None
        return [ci(x) for x in [a[:,0],a[:,1],a[:,2],a[:,0]-a[:,2]]]
    res['opp_ci']=bootstrap(False)
    if day is not None:res['opp_day']=bootstrap(True)
    def wts(mask):
        w=np.zeros(n)
        if day is None:w[mask]=1/mask.sum()
        else:
            ds=set(day[mask])
            for d in ds:
                rr=set(rec[mask&(day==d)])
                for r in rr:
                    b=mask&(day==d)&(rec==r)
                    w[b]=1/(len(ds)*len(rr)*b.sum())
        assert abs(w.sum()-1)<1e-10
        return w
    def decomp(weight):
        data=[]
        for m in bands:
            w=wts(m) if weight else m/m.sum()
            p=w@opp; M=w@Y
            assert np.max(abs(M-(w*opp)@Y))<1e-9
            data.append(dict(p=float(p),mean=M.tolist(),conditional=(M/p).tolist()))
        return data
    res['original']=decomp(True)
    a,b=[m&opp for m in (bands[0],bands[2])]
    def top(w):
        x=Y[:,2]
        rank=np.flatnonzero(a)
        score=x*w
        idx=rank[np.argsort(score[rank],kind='stable')[:20]]
        total=score.sum()
        keep=np.ones(n,bool);keep[idx]=False
        delta=Y[bands[2]&keep].mean(0)-Y[bands[0]&keep].mean(0)
        return dict(rows=[[int(i),float(x[i]),float(score[i]/total)] for i in idx],
            sum=float(total),fraction=float(score[idx].sum()/total),absolute=float(abs(score[idx]).sum()/abs(score).sum()),
            removed_cond=float(score[keep].sum()/(w*opp)[keep].sum()),removed_delta=delta.tolist(),
            removed_mean=float(score[keep].sum()/w[keep].sum()))
    res['top']=top(bands[0].astype(float))
    res['weighted_top']=top(wts(bands[0]))
    Z=X[:,2]-X[:,:2].mean(1)
    S=bands[2]/bands[2].sum()-bands[0]/bands[0].sum()
    contrib=Z*S
    topz=np.argsort(-contrib,kind='stable')[:20]
    keep=np.ones(n,bool);keep[topz]=False
    diff=Y[keep&bands[2]].mean(0)-Y[keep&bands[0]].mean(0)
    def shape(m):
        return dict(q=np.quantile(Z[m],[.05,.25,.5,.75,.95]).tolist(),
            nz=int(np.count_nonzero(Z[m])),negative=int((Z[m]<0).sum()),positive=int((Z[m]>0).sum()))
    res['hetero']=dict(z=float(contrib.sum()),fraction=float(contrib[topz].sum()/contrib.sum()),
        removed_delta=diff.tolist(),removed_z=float(diff[2]-diff[:2].mean()),
        which=np.bincount(g[topz],minlength=3).tolist(),shape=[shape(m) for m in bands],
        nonzero_shape=[shape(m&(Z!=0)) for m in bands])
    def factors(m):
        masks=[m&(s==i) for i in range(3)]
        q=np.array([z.sum()/m.sum() for z in masks])
        p=np.array([opp[z].mean() for z in masks])
        M=np.array([Y[z&opp].mean(0) for z in masks])
        return [q,p,M]
    lo,hi=bands[0],bands[2]
    p0,p1=[opp[z].mean() for z in (lo,hi)]
    m0,m1=[Y[z&opp].mean(0) for z in (lo,hi)]
    res['two']=[((p1-p0)*(m1+m0)/2).tolist(),((p1+p0)*(m1-m0)/2).tolist()]
    if min(z['n'] for i in (0,2) for z in res['speedopp'][i])>=30:
        f0,f1=factors(lo),factors(hi)
        def pred(t):return (t[0]*t[1])@t[2]
        parts=np.zeros((3,4))
        for perm in permutations(range(3)):
            cur=f0.copy()
            for i in perm:
                start=pred(cur);cur[i]=f1[i]
                parts[i]+=(pred(cur)-start)/6
        assert np.max(abs(parts.sum(0)-(Y[hi].mean(0)-Y[lo].mean(0))))<1e-9
        res['three']=parts.tolist()
    return res
wextra="""
K,X=womd([30])
ids=json.loads(read(next(p for p in pins if p.endswith('FINAL_IDS.json'))))['ids']
hist=Path('/mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_HISTORY.csv').read_bytes()
assert hashlib.sha256(hist).hexdigest()=='2decaf62a49f8b8423cf1df393949c3eba86bec21c39a814a0d86eb8a7dff792'
rows=list(csv.DictReader(io.StringIO(hist.decode())))
t={z['scenario_id']:z for z in rows}
assert len(t)==len(rows)==len(ids) and set(t)==set(ids)
speed=np.array([float(t[i]['v0']) for i in ids])
L=np.array([int(float(t[i]['L_w'])) for i in ids])
raw=read(next(p for p in pins if p.endswith('windows.jsonl')))
check={z['scenario_id']:z['L'] for z in map(json.loads,raw.splitlines())}
assert np.array_equal(L,[check[i] for i in ids])
print(json.dumps(extra(X,K[:,0],L,speed),allow_nan=False))
"""
if __name__=='__main__':
    h='6aa2aa6cf202e5a034bd688bad389545ccfc8474763ee987fa86b2c6a2dd5211'
    pin(D/'EXTRA_LOCK.md',h)
    pin(D/'CLAIMS_EXTRA_LOCK.txt','48e8eb278eeabb1c6c22de97720d273e316f4fecd658bd3f02e14aa160e9a16e')
    base=json.loads(pin(D/'RESULTS.json','41a954890c37a92316c7c0358a1956a697412b721a4c130bbfbf4f1712c7aa4f'))
    ids,d,r,c,k,X=dev()
    rows=[json.loads(x) for x in local(20).splitlines() if x.startswith('[')]
    a=extra(X,k,np.array([z[4] for z in rows]),np.array([z[5] for z in rows]),d,c,r)
    b,log=run241(common+inspect.getsource(extra)+wextra)
    dw=json.loads(local(6))['groups']
    ww=json.loads(next(x[7:] for x in local(22).splitlines() if x.startswith('CL1231 ')))
    for tag,z in [('dev',a),('WOMD',b)]:
        for j in range(3):
            assert np.max(abs(np.array(z['all'][j]['mean'])-base[tag]['dist'][j]['mean']))<1e-9
            target=dw[j] if tag=='dev' else ww['summary'][-1]['rows'][j]
            assert abs(z['original'][j]['p']-target['p'])<1e-9
            assert abs(z['original'][j]['conditional'][-1]-target['conditional_E' if tag=='dev' else 'conditional'])<1e-9
            if tag=='WOMD':
                for u in range(3):
                    assert abs(z['opp'][j]['mean'][u]-ww['summary'][u]['rows'][j]['conditional'])<1e-9
            assert [x['n'] for x in z['speed'][j]]==(dw if tag=='dev' else ww['composition'])[j]['speed_counts']
        print(tag,z['hetero']['fraction'],z['top']['fraction'],z.get('three'))
    with (D/'EXTRA.json').open('x',encoding='utf8') as f:
        json.dump(dict(scope='post hoc exploratory | not registered',lock=h,log=log,script=sha(Path(__file__).read_bytes()),dev=a,WOMD=b),f,allow_nan=False,indent=2)
