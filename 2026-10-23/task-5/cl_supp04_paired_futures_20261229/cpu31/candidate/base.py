"""SUPP04. In-memory, synthetic only. No files from the experiment are inputs."""
import sys, hashlib, types, datetime, time, os, ctypes, importlib.util
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
HERE=Path(__file__).resolve().parent
REC=HERE/'records'
FIT=HERE.parent/'cl1329_keyan11/da29/r2/collect_01/fit29'
def filehash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def digest(x):
    return hashlib.sha256(np.ascontiguousarray(x).view(np.uint8)).hexdigest()
def say(*x):
    print(datetime.datetime.now().astimezone().isoformat(),*x,flush=True)
def peak():
    if sys.platform.startswith('linux'):
        import resource
        return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)*1024
    class Mem(ctypes.Structure):
        _fields_=[('cb',ctypes.c_uint32),('faults',ctypes.c_uint32)]+[(k,ctypes.c_size_t) for k in 'peak rss pp p np n page maxpage'.split()]
    counter=Mem()
    counter.cb=ctypes.sizeof(counter)
    if not ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(-1),ctypes.byref(counter),counter.cb):
        raise ctypes.WinError()
    return int(counter.peak)
def load():
    # An explicit package, without executing a package initializer or changing original source.
    m=types.ModuleType('fourfit')
    m.__path__=[str(FIT)]
    sys.modules['fourfit']=m
    for line in (REC/'fit.tsv').read_text('utf8').splitlines():
        name,h=line.split()
        if filehash(FIT/name)!=h:raise RuntimeError(('dependency',name))
load()
from fourfit import cl298_core as F, native, common
Z,Q,K5,K9,AC,P,W,C=F.Z,F.Q,F.K5,F.K9,F.AC,F.P,F.W,F.C
GRID=NS(grid_thresholds=native.Grid.grid_thresholds,agg3=native.average)
TOL=native.Grid.SEL_TOL_MM
PAR=tuple((al,la) for al in K9.ALPHAS for la in K9.LAM8)
ARMS=('Q','R','D')
OLD=('S|F0','CG|F0','Sdonor|F0')
def bind(files):
    say('Python',sys.version,'numpy',np.__version__,'pid',os.getpid(),'argv',sys.argv)
    for f in files:say('source',f,filehash(HERE/f))
    for name,mod in sorted(sys.modules.items()):
        if name.startswith('fourfit.'):say(name,filehash(Path(mod.__file__)))
class Missing(ValueError):pass

class Cross:
    """Extend tables to |K|=4 and model targets to |K|=3. K is always the receiver exclusion."""
    def __init__(self,z):
        self.z=z
        d=z.d
        keys=Z.all_keys(4)
        self.train=tr={k:d.repl & ~np.isin(d.fold,sorted(k)) for k in keys}
        if any(not np.any(t) for t in tr.values()):raise Missing('empty calibration fold')
        try: tab=AC.correction_tables(d,z.E,keys,tr,True)
        except ValueError as exc:raise Missing(str(exc)) from exc
        self.R={k:np.stack([z.E[i]-tab[Z.resid_key(k,f)][i] for i,f in enumerate(d.fold)]) for k in keys if len(k)<=3}
        self.cal=np.stack([tab[frozenset([f])][i] for i,f in enumerate(d.fold)])
        del tab
        self.pred=AC.predictions(d,z.X[d.repl],{k:r for k,r in self.R.items() if len(k)<=2},tr)
        self.fits={}
        self.rank=np.argsort(np.argsort(np.asarray(d.window_id)))
    def indices(self,K):
        idx=np.flatnonzero(self.train[K])
        if len(idx)<201:raise Missing(('fewer than 201',sorted(K),len(idx)))
        return idx
    def nearest(self,k,recv):
        idx=self.indices(k)
        v=self.z.d.v0
        # Stable ordering on window IDs breaks absolute-speed ties, including duplicate speeds.
        lex=idx[np.argsort(self.rank[idx])]
        uniq,back=np.unique(v[recv],return_inverse=True)
        blocks=[]
        for part in np.array_split(uniq,max(1,(len(uniq)+127)//128)):
            ix=np.argsort(abs(part[:,None]-v[lex]),axis=1,kind='stable')[:,:201]
            blocks.append(lex[ix])
        return np.concatenate(blocks)[back.reshape(-1)]
    def donor_pred(self,K,al):
        d,X=self.z.d,self.z.X
        arr=np.zeros_like(self.z.E)
        for f in sorted(set(range(5))-set(K)):
            k=Z.resid_key(K,f)
            if (k,al) not in self.fits:
                train=self.train[k]
                self.fits[k,al]=Q.Ridge(X[train],self.R[k][train].reshape(-1,60),al)
            ix=np.flatnonzero(d.repl & (d.fold==f))
            arr[ix]=self.fits[k,al].predict(X[ix]).reshape(-1,30,2)
        return arr
    def residual(self,a):
        return np.stack([self.R[Z.model_key(a,b)][i] for i,b in enumerate(self.z.d.fold)])
def deltas(z,i):
    act=z.acts[i]
    Y,k=act['Y'],act['kind']
    return Y[k==C.A_REP]-Y[np.flatnonzero(k==C.A_S0)[0]]
def table(n):
    return NS(sc=np.full((3,40,n),np.nan),j=np.full((3,40,n),-1,dtype=np.int64),g=np.zeros((3,40,n)))
def single(c,a):
    # Execute the point-mass special case from scratch, with the same source axis and arithmetic.
    z=c.z
    d=z.d
    r=c.residual(a)
    t=table(d.n)
    ix=np.flatnonzero(d.repl)
    for j,(al,la) in enumerate(PAR):
        correction=la*c.pred[a,al][ix]
        t.sc[1,j,ix]=W.gate_score(correction)
        t.g[1,j,ix]=Q.corr_gain(r[ix],correction)
    for i in ix:
        pri=K9.prior_stack(np.stack([c.pred[a,al][i] for al in K9.ALPHAS]),K9.LAM8)
        for arm,src in ((0,i),(2,z.donor[i])):
            if src<0:continue
            act=z.acts[src]
            Y,k=act['Y'],act['kind']
            s=int(np.flatnonzero(k==C.A_S0)[0])
            sw=k==C.A_REP
            sc,j=F.score_menu(Y,s,sw,pri)
            t.sc[arm,:,i]=sc
            t.j[arm,:,i]=j
            t.g[arm,:,i]=F.realize_menu(Y,s,sw,r[i:i+1],np.zeros(len(j),dtype=int),j)
    return t
def candidates(d,a,tab,kappa):
    tr=np.flatnonzero(d.repl & (d.fold!=a))
    result=[[] for _ in ARMS]
    for b in range(3):
        for j,(al,la) in enumerate(PAR):
            grid=Z.grid_candidates(GRID,d,tab.sc[b,j,tr],tab.g[b,j,tr],tr,d.fold!=a)
            result[b].extend(dict(row,alpha=al,lam=la,kappa=kappa,par=j) for row in grid)
    return result
def choose(rows,b):
    high=max(r['U'] for r in rows)
    kept=[r for r in rows if high-r['U']<=TOL]
    k=min(r['kappa'] for r in kept)
    return (K9.select_s if b==2 else K5.select_joint3)([r for r in kept if r['kappa']==k],TOL)
def blank(n):
    return NS(idx=np.full((3,n),-1,dtype=np.int64),act=np.zeros((3,n),bool),gain=np.zeros((3,n)),
              action=np.zeros((3,n,30,2)),score=np.full((3,n),np.nan),raw=np.zeros((3,n)),chosen=[])
def apply(c,a,out,tabs,rows,medians=None):
    z,d=c.z,c.z.d
    te=np.flatnonzero(d.repl & (d.fold==a))
    chosen=[choose(rs,b) for b,rs in enumerate(rows)]
    out.chosen.append(chosen)
    for b,ch in enumerate(chosen):
        k,j=ch['kappa'],ch['par']
        t=tabs[k]
        s=t.sc[b,j,te]
        out.score[b,te]=s
        out.raw[b,te]=t.g[b,j,te]
        out.gain[b,te],out.act[b,te]=W.gated(t.g[b,j,te],s,ch['tau'])
        if b==1:
            out.action[b,te]=medians[j] if k else -(ch['lam']*c.pred[a,ch['alpha']][te])
        else:
            for i in te:
                src=i if b==0 else z.donor[i]
                if src<0:continue
                h=t.j[b,j,i]
                if h<0:raise RuntimeError('winner absent')
                out.idx[b,i]=h
                out.action[b,i]=deltas(z,src)[h]
    return chosen
def zero_path(c):
    out=blank(c.z.d.n)
    for a in range(5):
        t=single(c,a)
        apply(c,a,out,[t],candidates(c.z.d,a,t,0))
    return out
def original(z):
    dbg={}
    res=F.score_ext(z.d,z.X,z.Y0,z.E,z.acts,z.donor,native.Grid,native.average,lambda a:z.d.fold!=a,
                    strict_tables=True,workers=1,log=lambda x:say('old',x),_debug=dbg)
    return res,dbg
