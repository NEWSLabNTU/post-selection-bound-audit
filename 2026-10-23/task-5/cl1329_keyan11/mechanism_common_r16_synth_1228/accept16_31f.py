"""accept16.py, 31F retention delta only. Reuse the already saved 'both' input.
No core/selection/fit/interval run. The two saved labels are the very same bytes.
"""
from accept16 import D,R,raw,emit,compare,pins,hashlib,json,np
from account16 import traj
from inspect import getsource


def require(ok,why):
    if not ok:raise ValueError(why)


def retained_pair(m,h,signed_s,signed_g,s,g):
    """Both operands are the executed displacements in mm. No post-gate substitution."""
    require(type(m) is bool and type(h) is bool and s.shape==g.shape==(30,2)
            and np.isfinite(s).all() and np.isfinite(g).all(),'pair-shape')
    def L(x):
        return float(np.hypot(x[:,0],x[:,1]).mean())
    return {'m':m,'h':h,'S':float(signed_s),'CG':float(signed_g),
            'S.distance':L(s),'G.distance':L(g),'SG.distance':L(s-g)}

def check_pair(x,y,tol):
    require(all(type(y[k]) is bool and x[k]==y[k] for k in ('m','h')),'pair-gates')
    for k in ('S','CG','S.distance','G.distance','SG.distance'):
        require(type(y[k]) in (float,int) and np.isfinite(y[k]) and abs(x[k]-y[k])<=tol,'pair-value')
    a,b,d=(y[k] for k in ('S.distance','G.distance','SG.distance'))
    require(min(a,b,d)>=0 and abs(y['S']-y['CG'])<=d+tol,'executed-bound')
    if not y['m']:
        require(y['S']==a==0 and abs(d-b)<=tol,'S-closed')
    if not y['h']:
        require(y['CG']==b==0 and abs(d-a)<=tol,'CG-closed')

def run():
    patch=D.parent/'primary_29a/p12_29h/link_h/29i/29j/AB_ON_WF_31F.diff'
    require(pins(patch)=='6ac6b1aba631b6273501416546baf947b7beadb2cd6a33db8478bbf46fd96a61','patch')
    text=patch.read_text(encoding='utf8')
    for func in (retained_pair,check_pair):
        same='\n'.join('+'+line for line in getsource(func).splitlines()) in text
        print(func.__name__,'same source observed',same,'expected True',flush=True)
        require(same,'source')
    name=R/'mock_AutoBot_both.json'
    require(pins(name)==pins(R/'mock_Wayformer_both.json')==
            '4484200568989294db0d7bbe729408380c49628e5689d7af78c09249d9c699cc','same input')
    old=json.loads(name.read_text(encoding='utf8'))
    require(len(old)==3,'seeds')
    local=[]
    for seed,a in enumerate(old):
        rows=raw('AutoBot',seed,'both')
        require(hashlib.sha256(repr(rows).encode()).hexdigest()==a['source'],'axis origin')
        axis=[[r[0],r[1],any(op=='replace' for op,_,_ in r[7])] for r in rows]
        t,d=a['fields'],a['rows']
        live=[(i,f) for i,f,on in axis if on]
        require(all(len(x)==len(live) for x in (t['m'],t['h'],t['S'],t['G'],d['S'],d['CG'],
                                                d['S.distance'],d['G.distance'])),'missing column')
        sx,gx=map(traj,(np.asarray(t['S']),np.asarray(t['G'])))
        saved=[]
        for j,(i,f) in enumerate(live):
            pair=retained_pair(t['m'][j],t['h'][j],d['S'][j],d['CG'][j],sx[j],gx[j])
            saved.append(dict(pair,key=i,fold=f))
        local.append(dict(seed=seed,axis=axis,rows=saved))
    back=emit('mock_both_31f_pair.json',local)
    require(len(back)==len(local),'seed count')
    for seed,(expected,stored) in enumerate(zip(local,back)):
        rows=stored['rows']
        require(stored['seed']==seed and stored['axis']==expected['axis']
                and len(rows)==len(expected['rows']),'axis')
        d,t=old[seed]['rows'],old[seed]['fields']
        for x,y in zip(expected['rows'],rows):
            require(x.keys()==y.keys() and (x['key'],x['fold'])==(y['key'],y['fold']),'row')
            check_pair(x,y,1.e-9)
        col=lambda k:np.array([y[k] for y in rows])
        for k in ('S','CG','S.distance','G.distance'):
            compare(6,col(k),d[k])
        # Exact stationary 30-frame axial fixture: subtract signed moves before abs.
        compare(6,col('SG.distance'),np.abs(np.subtract(t['S'],t['G'])))
        excess=np.abs(col('S')-col('CG'))-col('SG.distance')
        compare(6,np.maximum(excess,0.),0.)
        print('seed',seed,'pair rows observed',len(rows),'expected',len(d['S']),
              'max positive excess mm observed',float(max(0.,excess.max())),
              'expected <= 1e-9','gate pairs present',sorted(set(zip(col('m').tolist(),
              col('h').tolist()))),'both open unequal signs',int(np.sum(
              col('m') & col('h') & (np.multiply(t['S'],t['G'])<0))),flush=True)
    print('31F saved scalar-pair increment only: PASS',flush=True)


if __name__=='__main__':run()
