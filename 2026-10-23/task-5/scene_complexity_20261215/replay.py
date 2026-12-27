"""From T5: python -B scene_complexity_20261215/replay.py. CPU. No raw truth."""
import os,sys,csv,hashlib,io,math,json,re,subprocess,tempfile
from pathlib import Path
for k in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS']: os.environ[k]='1'
os.environ['CUDA_VISIBLE_DEVICES']=''
import numpy as np
if not __debug__: raise RuntimeError("No -O")
D=Path(__file__).resolve().parent
T=D.parent
lock='9c13678cbbb162ec7d849bd5e67dcb92c05fb24def41f0cad924e781d61ffa6a'
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h):
    data=p.read_bytes()
    assert sha(data)==h,p
    return data
pin(D/'METHODS_LOCK_r4.md',lock)
pin(D/'CLAIMS_METHODS_LOCK_r4.txt','3d4ed1002d3bb633c5fe8f52ddd926faff0da84f60b59081cdac6676d91fb329')
src=pin(D/'SOURCES.txt','abbc4c5753fb360b94efffacc6556ecb168b1d7040d6d6d623a54a0a888deca1').decode()
entries=[x.split('  ',1) for x in src.splitlines() if re.match('^[0-9a-f]{64}  ',x)]
def local(i):
    h,p=entries[i-1]
    return pin(T/p,h).decode('utf8')
remote={p:h for h,p in entries[30:]}
def run241(code):
    local(30)
    sh="""set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=''
nice -n 15 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
"""
    sh+='pins='+repr(remote)+'\n'+code+'\nPY\n'
    with tempfile.TemporaryDirectory(dir=D) as tmp:
        script=Path(tmp)/'cpu.sh'
        script.write_bytes(sh.encode())
        out=subprocess.run([sys.executable,'-B',str(T/entries[29][1]),'10.4.42.241','--script',str(script),'--timeout','480'],capture_output=True,encoding='utf8')
    status=re.search(r'\[ssh_log\] #(\d+) host=10.4.42.241 rc=0',out.stdout)
    if out.returncode or not status: raise RuntimeError(out.stderr[-1200:]+' '+out.stdout[-160:])
    print(status.group(),flush=True)
    return json.loads(out.stdout.splitlines()[0]),status[1]
def dev():
    rows=[json.loads(l) for l in local(20).splitlines() if l.startswith('[')]
    ids,d,r,c,L,_,k=map(np.array,zip(*rows))
    assert len(set(ids))==len(ids)==2915
    A=[]
    for j in (15,16,17):
        a={}
        for z in csv.DictReader(io.StringIO(local(j))):
            w=z['window_id']
            assert w not in a
            a[w]=float(z['total|N6|F0'])-float(z['total|S|F0'])
        assert set(a)==set(ids)
        A.append([a[w] for w in ids])
    X=np.array(A).T
    assert np.isfinite(X).all() and (X[L==0]==0).all()
    return ids,d,r,c,k,X
def olddev():
    ids,d,r,c,k,X=dev()
    ref=json.loads(local(6))
    y=np.column_stack([X,X.mean(1)])
    g=np.digitize(k,[5,10])
    assert np.bincount(g).tolist()==[a['windows'] for a in ref['groups']]
    strata={v:sorted(set(d[c==v])) for v in sorted(set(c))}
    B=ref['replicates']
    rng=np.random.Generator(np.random.PCG64(ref['seed']))
    picks={v:rng.integers(len(ds),size=(B,len(ds)),dtype=np.int32) for v,ds in strata.items()}
    daily=[]
    S=np.zeros((B,3)); N=np.zeros((B,3))
    def validmean(a,axis):
        n=np.isfinite(a).sum(axis)
        return np.divide(np.nansum(a,axis),n,out=np.full(n.shape,np.nan),where=n>0)
    for v,ds in strata.items():
        for i,di in enumerate(ds):
            rr=sorted(set(r[d==di]))
            byrec=np.full((len(rr),4,4),np.nan)
            for l,ri in enumerate(rr):
                for t in range(4):
                    mask=(d==di)&(r==ri)&((t==3)|(g==t))
                    if mask.any():byrec[l,t]=y[mask].mean(0)
            daily.append(validmean(byrec,0))
            ix=np.nonzero(picks[v]==i)[0]
            sample=rng.integers(len(rr),size=(len(ix),len(rr)),dtype=np.int32)
            a=validmean(byrec[sample,:3,3],1)
            np.add.at(S,ix,np.nan_to_num(a)); np.add.at(N,ix,np.isfinite(a))
    assert N.min()>0
    draw=S/N
    mu=validmean(np.array(daily),0)
    target=np.array([a['E_seed']+[a['E']] for a in ref['groups']]+[[-a['G'][0] for a in ref['replay']]])
    b=np.quantile(np.c_[draw,draw[:,2]-draw[:,0]],[.00625,.99375],axis=0).T
    want=np.array([a['nested']['E'] for a in ref['groups']]+[ref['delta']['nested']['E']])
    return mu,target,b,want,draw
common="""
import sys,json,hashlib,io,csv,math
from pathlib import Path
import numpy as np
def read(p):
    b=Path(p).read_bytes()
    assert hashlib.sha256(b).hexdigest()==pins[p]
    return b
def womd(radii):
    ids=json.loads(read(next(p for p in pins if p.endswith('FINAL_IDS.json'))))['ids']
    n=len(ids)
    assert len(set(ids))==n==5858
    census={}
    for l in read(next(p for p in pins if p.endswith('windows.jsonl'))).splitlines():
        z=json.loads(l)
        obs=z['context']+z['outside']
        keys={str(a['track_id']) for a in obs}
        assert len(keys)==len(obs)==z['N'] and str(z['sdc_id']) not in keys
        ds=[a['current_distance'] for a in obs if a['object_type']=='VEHICLE' and a['current_valid']]
        assert all(math.isfinite(x) and x>=0 for x in ds)
        w=z['scenario_id']
        assert w not in census
        census[w]=([sum(x<=r for x in ds) for r in radii],z['L'])
    assert len(census)==5867
    K=np.array([census[w][0] for w in ids])
    L=np.array([census[w][1] for w in ids])
    A=[]
    for p in sorted(x for x in pins if x.endswith('ARM_GAINS.csv')):
        vals=[]
        for i,z in enumerate(csv.DictReader(io.StringIO(read(p).decode('utf-8-sig')))):
            assert z['scenario_id']==ids[i] and int(z['compact_ordinal'])==i and int(z['replaceable'])==int(L[i]>0)
            vals.append(float(z['N6_F0_total_mm'])-float(z['S_F0_total_mm']))
        assert len(vals)==n
        A.append(vals)
    X=np.array(A).T
    assert X.shape==(n,3) and np.isfinite(X).all() and (X[L==0]==0).all()
    return K,X
"""
replay_w="""
K,X=womd([30])
g=np.digitize(K[:,0],[5,10])
n=len(g)
Y=np.c_[X,X.mean(1)]
mu=[Y[g==j].mean(0).tolist() for j in range(3)]+[Y.mean(0).tolist()]
I=np.eye(3)[g]
Z=np.c_[I,I*Y[:,3,None]]
rng=np.random.Generator(np.random.PCG64(20261115))
h=hashlib.sha256()
out=[]
for _ in range(100):
    idx=rng.integers(n,size=(200,n),dtype=np.int64)
    h.update(idx.astype('<i8',copy=False).tobytes())
    m=np.bincount((idx+n*np.arange(200)[:,None]).ravel(),minlength=200*n).reshape(200,n)@Z
    assert m[:,:3].min()>0
    out.extend(m[:,3:]/m[:,:3])
a=np.array(out)
band=np.quantile(np.c_[a,a[:,2]-a[:,0]],[.025,.975],axis=0).T
print(json.dumps([mu,band.tolist(),h.hexdigest(),np.bincount(g).tolist(),np.__version__]))
"""
def oldw():
    ref=local(22)
    t=json.loads(next(x[7:] for x in ref.splitlines() if x.startswith('CL1231 ')))
    (mu,b,h,counts,numpy),log=run241(common+replay_w)
    assert h==ref.splitlines()[0].split()[2]
    assert counts==[a['count'] for a in t['summary'][-1]['rows'][:3]]
    target=np.array([[z['E'] for z in s['rows']] for s in t['summary']]).T
    want=[t['primary'][j]['A95'][0] for j in [0,1,2,4]]
    return np.array(mu),target,np.array(b),np.array(want),log,numpy
def verify():
    a,u,b,v,_=olddev()
    p,q,r,s,log,numpy=oldw()
    result={'scope':'post hoc exploratory | not registered','lock':lock,'script':sha(Path(__file__).read_bytes()),'log':log,'numpy':[np.__version__,numpy]}
    for dataset,m,mt,ci,ct in [('dev',a,u,b,v),('WOMD',p,q,r,s)]:
        rows=[]
        for key,x,t in [(str(i),m[i,-1],mt[i,-1]) for i in range(3)]+[('high-low CI',ci[-1],ct[-1])]:
            err=float(np.max(np.abs(x-t)))
            print(dataset,key,x,'reference',t,'max error',err,flush=True)
            assert err<=1e-9
            rows.append(dict(key=key,computed=x.tolist(),original=t.tolist(),error=err))
        assert np.max(abs(m-mt))<=1e-9 and np.max(abs(ci-ct))<=1e-9
        result[dataset]=dict(checks=rows,means=m.tolist(),bands=ci.tolist())
    result['status']='PASS 8/8'
    with (D/'REPLAY.json').open('x',encoding='utf8') as f:json.dump(result,f,indent=2)
    print(result['status'])
if __name__=='__main__':verify()
