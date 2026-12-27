"""MTR WOMD, post-joint PC review. No data access or output path.
The caller must already have authenticated the FINAL handoffs, roster, approvals,
read-only bytes and any primary point. Nothing in this file authorises that work."""
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import json
import math
import re
import numpy as np

PIN = '409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046'
KERNEL = Path(__file__).resolve().parents[4] / 'cl1329_keyan11/b2_1226/pc_fallback_folds_1226/fallback.py'
SEEDS=(20261006,20261007,20261008)
ST,AC,PR='F_statistics','F_acted','F_product'
C,G,S,D,N=('C|F0','CG|F0','S|F0','Sdonor|F0','N6|F0')
ARMS=(C,G,S,D,N)
MAIN=('W1','W4','W2')
TOTAL=('baseline',*ARMS,'S_choice','Sdonor_choice')
FLAGS=(*ARMS,'replaceable')
TAGS=('minus_CG','minus_donor_fill','minus_N6_fill','minus_S','same_windows_S_minus_C_F0')

class Stop(Exception):
    """Constant code only. No sensitive value in any candidate diagnostics."""

def need(ok,code):
    if not ok:
        raise Stop(code)

def digest(b):
    return sha256(b).hexdigest()

def pin(h):
    return type(h) is str and re.fullmatch('[a-f0-9]{64}',h) is not None

def shared():
    # Deliberately execute the verified bytes, not an unqualified name or cached pyc.
    path=KERNEL.resolve(strict=True)
    need(path==KERNEL,'kernel-location')
    data=path.read_bytes()
    need(digest(data)==PIN,'kernel-sha')
    mod=module_from_spec(spec_from_file_location('_pc27_c216',str(path)))
    exec(compile(data,str(path),'exec'),mod.__dict__)
    need(Path(mod.__file__)==path==Path(mod.mtr_fallback.__code__.co_filename)
         and mod.mtr_fallback.__globals__ is mod.__dict__,'kernel-origin')
    return mod

def ids_digest(keys):
    return digest(json.dumps(list(keys),ensure_ascii=False,separators=(',',':')).encode('utf8'))

def folds_of(keys):
    return np.array([int(digest(('womd-fold-v1|'+k).encode('utf8')),16)%5 for k in keys])

def array(x,n,kind='f'):
    a=np.asarray(x)
    need(a.dtype.kind in kind and a.shape==(n,) and np.isfinite(a).all(),'vector')
    return a

def bit(x,n):
    a=array(x,n,'bifu')
    need(np.isin(a,(0,1)).all(),'bit')
    return a.astype(bool)

@dataclass(frozen=True)
class Roster:
    # All fields must be supplied independently of the computed statistics.
    ids: tuple
    order_sha256: str
    index: str
    folds: np.ndarray
    own: np.ndarray
    speed_ids: tuple
    v0: np.ndarray

def partition(roster):
    """Only a label-free roster is admitted. No arm, gate, error or outcome argument."""
    need(type(roster) is Roster,'roster-schema')
    ids=roster.ids
    n=len(ids)
    need(n and type(ids) is tuple and all(type(i) is str and i for i in ids)
         and len(set(ids))==n and ids_digest(ids)==roster.order_sha256
         and pin(roster.index) and roster.speed_ids==ids,'order')
    f=array(roster.folds,n,'iu')
    need(set(f)==set(range(5)) and np.array_equal(f,folds_of(ids)),'fold')
    own=bit(roster.own,n)
    v=array(roster.v0,n)
    need(v.dtype==np.float64 and (v>=0).all(),'fit-speed')
    layer=np.full(n,-1,dtype=int)
    boundaries=[]
    for a in range(5):
        train=v[(f!=a)&own]
        need(len(train)>0,'no-training-support')
        cuts=np.quantile(train,tuple(i/10 for i in range(1,10)))
        at=(f==a)
        layer[at]=np.searchsorted(cuts,v[at],side='right')
        # Independent assignment, including repeated cut points.
        need(np.array_equal(layer[at],(v[at,None]>=cuts).sum(axis=1)),'boundary')
        boundaries.append(tuple(map(float,cuts)))
    return f,own,layer,tuple(boundaries),{'P10':layer<3,'near_stationary':v<0.05}

def matrix(n):
    need(0<n<=32768,'matrix-shape')
    out=np.empty((20000,n),dtype=np.int16)
    g=np.random.Generator(np.random.PCG64(20261115))
    for j in range(0,20000,100):
        out[j:j+100]=g.integers(0,n,(100,n))
    out.flags.writeable=False
    return out

def matrix_proof(M,n):
    need(M.shape==(20000,n) and M.dtype.kind in 'iu','matrix-shape')
    # Independent chunking. Never create another analysis stream or a full int64 matrix.
    g=np.random.Generator(np.random.PCG64(20261115))
    for j in range(0,len(M),250):
        need(np.array_equal(M[j:j+250],g.integers(0,n,(250,n))),'matrix-order')
    h=sha256()
    for j in range(0,2000,100):
        h.update(np.ascontiguousarray(M[j:j+100],dtype='<i8').tobytes())
    return h.hexdigest()

def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs),'repeated-field')
    return d

def latest(receipts,arm):
    candidates=[x for x in receipts if x==arm or re.fullmatch(arm+r'_(?:[2-9]|[1-9][0-9]+)',x)]
    need(candidates and not any(x.startswith(arm+'_') and x not in candidates for x in receipts),'receipt')
    return max(candidates,key=lambda k:(len(k),k))

def decode(blob,name,pin_sha,seed,subset,n):
    """One whole immutable buffer per member. Parse offsets, retain only approved vectors."""
    need(type(blob) is bytes and digest(blob)==pin_sha,'member-sha')
    edge=blob.find(b'\n')
    need(edge>0,'header')
    h=json.loads(blob[:edge],object_pairs_hook=unique)
    need(h['seed']==seed and h['version']==1 and h['arm']==name,'member')
    pos=edge+1
    seen=set()
    a={}
    for col,shape in h['arrays']:
        need(col not in seen and type(shape) is list and all(type(k) is int and k>=0 for k in shape),'layout')
        seen.add(col)
        end=pos+8*math.prod(shape)
        need(end<=len(blob),'length')
        if col in subset:
            need(shape==[n],'vector-shape')
            v=np.frombuffer(blob,dtype='<f8',count=n,offset=pos)
            need(np.isfinite(v).all(),'nonfinite')
            a[col]=v
        pos=end
    need(pos==len(blob) and set(a)==set(subset),'missing-or-trailing')
    return h,a

def unpack(handed,buffers,passes,roster,prefix,eps):
    """Use authenticated handed[seed]['receipts'] only, no folder enumeration."""
    n=len(roster.ids)
    out={}
    for seed,state in handed.items():
        receipts=state['receipts']
        need(state['seed']==seed and state['index']==roster.index and pin(receipts['F']),'state')
        passed=seed in passes
        names=[latest(receipts,k) for k in (ST,AC,PR)]
        need(set(buffers[seed])==set(names),'final-version')
        items=[]
        for key,fields in zip(names,(TOTAL,FLAGS,MAIN)):
            head,vals=decode(buffers[seed][key],key,receipts[key],seed,fields if passed else (),n)
            need(head['source']==receipts['F'] and head['index']==roster.index and
                 head['gate']['pass'] is passed,'identity')
            items.append((head,vals))
        (h,t),(j,v),(p,w)=items
        need(h['gate']==j['gate']==p['gate'],'gate')
        r=h['table']['resampling']
        need(r['indices_sha256']==prefix and r['scenarios']==n and r['replicates']==2000,'prefix')
        if passed:
            need(j['order_sha256']==roster.order_sha256 and h['unit']=='mm','unit-order')
            need(type(eps) in (float,int) and math.isfinite(eps) and eps>=0 and p['eps']==eps,'eps')
        out[seed]=tuple(items)
    return out

def checked_rows(records,passes,own,f,fold_counts):
    result=[]
    n=len(f)
    need(set(fold_counts)<=set(passes),'fold-count-roster')
    for seed in passes:
        (h,t),(j,v),(p,w)=records[seed]
        need(np.array_equal(bit(v['replaceable'],n),own),'mask')
        on={k:bit(v[k],n) for k in ARMS}
        need(np.array_equal(on[C],own),'plain-mask')
        base=t['baseline']
        inc={k:t[k]-base for k in ARMS}
        for k,b in on.items():
            need(not (b&~own).any() and np.array_equal(t[k][~b],base[~b]),'closed')
            need(j['counts'][k]==dict(acted=int(b.sum()),abstained=int((own&~b).sum()),
                                      not_replaceable=int((~own).sum())),'counts')
            need(np.isfinite(inc[k]).all(),'finite-increment')
        for col,k in (('S_choice',S),('Sdonor_choice',D)):
            i=t[col]
            need((i>=-1).all() and np.equal(i,np.floor(i)).all() and np.array_equal(i>=0,on[k]),'choice')
        # A second source for the S counts. No independent per-fold counter is assumed.
        native=p['native27']
        need(native['windows']==n and j['counts'][S]==dict(acted=native['acted'],
             abstained=native['abstain_nonempty'],not_replaceable=native['empty_swap']),'native-counts')
        for k,by_fold in fold_counts.get(seed,{}).items():
            need(k in ARMS and by_fold=={str(i):int(on[k][f==i].sum()) for i in range(5)},'fold-counts')
        # Exact first-read comparison in check_records42.product. Never use S-CG as W2.
        for k,ref in zip(MAIN,(inc[S],inc[N],t[S]-t[N])):
            need(np.array_equal(w[k],ref),k)
        need(np.allclose(w['W1'],w['W4']+w['W2'],rtol=0.,atol=p['eps']),'dual')
        agree(inc[S]-inc[N],w['W2'],'W2-increments',p['eps'])
        result.append((inc,on,t,j))
    return result

def mean_seed(x):
    y=np.stack(x)
    need(y.ndim==2,'seed-axis')
    return y.mean(axis=0)

def reduction(M,Y,masks):
    """Paired columns on each mask. The denominator is the draw's actual mass."""
    n=M.shape[1]
    need(Y.ndim==2 and Y.shape[0]==n and np.isfinite(Y).all(),'draw-input')
    X=np.column_stack([np.column_stack((Y*m[:,None],m.astype(float))) for m in masks])
    out=np.empty((len(M),len(masks),Y.shape[1]+1))
    for j in range(0,len(M),100):
        b=M[j:j+100].astype(np.int64,copy=False)
        idx=b+np.arange(len(b))[:,None]*n
        counts=np.bincount(idx.ravel(),minlength=b.size).reshape(b.shape)
        out[j:j+len(b)]=(counts@X).reshape(len(b),len(masks),-1)
    need(np.isfinite(out).all(),'sum')
    masses=out[:,:,-1]
    return out[:,:,:-1],masses

def ratio(x,n):
    return np.divide(x,n,out=np.full_like(x,np.nan,dtype=float),where=np.asarray(n)>0)

def result(point,draws,n):
    need(point is None or np.isfinite(point),'point')
    defined=np.isfinite(draws)
    good=bool(defined.all())
    return dict(point=float(point) if point is not None else None,n=int(n),
                A95=list(map(float,np.quantile(draws,[.025,.975]))) if good and point is not None else None,
                missing=None if good and point is not None else ('empty_support' if not n else 'empty_draw'))

def agree(a,b,code,eps):
    need(np.allclose(a,b,rtol=0.,atol=eps,equal_nan=True),code)

def validate_split(mass,sums,n,eps):
    need(np.array_equal(mass[:,0]+mass[:,1],mass[:,2]) and (mass[:,2]==n).all(),'draw-denominator')
    full=sums[:,2,4]/n
    d0,d1=(ratio(sums[:,k,4],mass[:,k]) for k in (0,1))
    # Contributions keep the full denominator even on draws where one conditional mean is NA.
    agree(sums[:,0,4]/n+sums[:,1,4]/n,full,'contribution',eps)
    valid=(mass[:,0]>0)&(mass[:,1]>0)
    w=mass[:,0]/n
    agree((w*d0+(1.-w)*d1)[valid],full[valid],'weighted-D',eps)
    I=d0-d1
    agree(I[valid],((sums[valid,0,4]*mass[valid,1]-sums[valid,1,4]*mass[valid,0])/
                   (mass[valid,0]*mass[valid,1])),'paired-I',eps)
    R=sums[:,2,5]/n
    agree(R,sums[:,0,3]/n+sums[:,1,4]/n,'weighted-R',eps)
    slow_s=ratio(sums[:,0,3],mass[:,0])
    agree(R[valid],(w*slow_s+(1.-w)*d1)[valid],'weighted-R-conditional',eps)
    return I,R

def check_retreat(r,low,g):
    need((r[low]==0).all() and np.array_equal(r[~low],g[~low]),'retreat')

def low_speed(rows,low,M,eps):
    n=len(low)
    masks=(low,~low,np.ones(n,dtype=bool))
    series=[]
    for inc,on,t,j in rows:
        r=np.where(low,0.,inc[G])
        check_retreat(r,low,inc[G])
        delta=inc[S]-inc[G]
        rv=inc[S]-r
        need(np.array_equal(rv,np.where(low,inc[S],delta)),'R-window')
        series.append(np.column_stack((inc[C],inc[G],inc[N],inc[S],delta,rv)))
    Y=np.mean(series,axis=0)
    s,b=reduction(M,Y,masks)
    # Add the point as row zero to use the same identities and empty-group checks.
    q=np.stack([Y[m].sum(axis=0) for m in masks])
    count=np.array([m.sum() for m in masks])
    sums,mass=np.concatenate((q[None],s)),np.vstack((count,b))
    I,R=validate_split(mass,sums,n,eps)
    cols=('C','CG','N6','S')
    groups={}
    for i,where in enumerate(('low','rest')):
        z=ratio(sums[:,i],mass[:,i,None])
        u=int(count[i])
        arms={k:result(z[0,j] if u else None,z[1:,j],u) for j,k in enumerate((*cols,'D'+str(i)))}
        arms['contribution']=float(q[i,4]/n)
        groups[where]=arms
    return dict(groups=groups,full_D=float(q[2,4]/n),
                I=result(I[0] if count[:2].all() else None,I[1:],n if count[:2].all() else 0),
                R=result(R[0],R[1:],n))

def exact(x):
    return Fraction.from_float(float(x))

def paired_point(st,dt,m):
    # Compute separately from the two raw arms, with no subtraction of rounded displays.
    K=len(st)*int(m.sum())
    if not K:
        return None,None,None
    s=sum((exact(x) for y in st for x in y[m]),Fraction())/K
    d=sum((exact(x) for y in dt for x in y[m]),Fraction())/K
    p=sum((exact(x)-exact(y) for a,b in zip(st,dt) for x,y in zip(a[m],b[m])),Fraction())/K
    need(p==s-d,'donor-exact')
    return float(p),float(s),float(d)

def donor(rows,own,M,eps,primary,passes):
    masks=(np.ones(len(own),bool),own)
    st=[t[S] for inc,on,t,j in rows]
    dt=[t[D] for inc,on,t,j in rows]
    paired=mean_seed([x-y for x,y in zip(st,dt)])
    z,count=reduction(M,paired[:,None],masks)
    values={}
    for i,(key,m) in enumerate(zip(('all','own'),masks)):
        p,s,d=paired_point(st,dt,m)
        if p is not None:
            agree(p,paired[m].mean(),'donor-direct',eps)
        sample=ratio(z[:,i,0],count[:,i])
        values[key]=dict(paired=result(p,sample,m.sum()),S_mm=s,Sdonor_mm=d,
                         independent_S='not_evidenced',independent_Sdonor='not_evidenced')
    if primary is not None:
        # This is mtr_parent29's repr(float()) point, never a value rounded for display.
        member='joint' if len(passes)>1 else str(passes[0])
        need(set(primary)=={'member','line','unit','column','raw'} and
             (primary['member'],primary['line'],primary['unit'],primary['column'])==
             (member,'MTR-F','mm','S_S0_mm'),'main-column')
        ref=float(primary['raw'])
        # Reproduce the original strided column reduction of the 8-column matrix.
        block=np.zeros((len(st[0]),8))
        block[:,6]=mean_seed(st)
        orig=float(block[:,6].mean())
        need(primary['raw']==repr(ref) and orig.hex()==ref.hex(),'main-point')
        values['all']['independent_S']='matched_original_point'
    return values

def check_fold_totals(fb,rows,passes,own,f):
    for s,(inc,on,t,j) in zip(passes,rows):
        r=fb['table']['seeds'][str(s)]
        cg=j['counts'][G]
        a=on[G]
        # Check the first difference independently on total gains, selecting before subtraction.
        plus=np.where(a,t[G],t[S])-t[G]
        need(np.array_equal(plus,np.where(a,0.,inc[S])),'first-diff')
        for key,off in (('all',cg['abstained']+cg['not_replaceable']),('own',cg['abstained'])):
            need(r[key]['cg_closed']==off and r[key]['s_in_closed']==int((~on[G]&on[S]).sum()),'closed-count')
        need(set(r['fold_totals'])==set(map(str,range(5))),'fold-list')
        for k in range(5):
            o=(f==k)&own&~on[G]
            u=o&on[S]
            want=dict(n_O=int(o.sum()),n_U=int(u.sum()),
                      sum_C_F0_O_mm=float(inc[C][o].sum(dtype=np.float64)),
                      sum_C_F0_U_mm=float(inc[C][u].sum(dtype=np.float64)))
            need(want==r['fold_totals'][str(k)],'fold-evidence')

def analyse(*,roster,handed,buffers,passes,draws,eps,primary=None,fold_counts=None,mode='three'):
    """Review interface only. No loader or approval. No output except in-memory aggregates.
    Pre06 has one real rehearsal seed. Never fabricate two seed records for that interface."""
    expected={'three':SEEDS,'pre06':SEEDS[:1]}.get(mode)
    need(expected and tuple(handed)==tuple(buffers)==expected and
         tuple(s for s in expected if s in passes)==passes,'roster')
    f,own,layer,cuts,groups=partition(roster)
    need(type(passes) is tuple and all(type(k) is int for k in passes),'passers')
    prefix=matrix_proof(draws,len(f))
    rec=unpack(handed,buffers,passes,roster,prefix,eps)
    rows=checked_rows(rec,passes,own,f,{} if fold_counts is None else fold_counts)
    fb=None
    if mode=='three':
        shared_core=shared()
        fb=shared_core.mtr_fallback(records={s:v[:2] for s,v in rec.items()},passers=passes,
             ids=roster.ids,folds=f,order_sha256=roster.order_sha256,index=roster.index,
             receipts={s:r['receipts']['F'] for s,r in handed.items()},draws=draws)
        check_fold_totals(fb,rows,passes,own,f)
    scope='joint' if len(passes)>1 else 'single_only' if passes else 'no_passer'
    if not passes:
        need(primary is None,'no-primary')
        return dict(scope=scope,passers=[],fallback=fb,stationary=None,donor=None)
    return dict(scope=scope,passers=list(passes),unit='mm',fallback=fb,
        fold_counts_checked={str(s):sorted((fold_counts or {}).get(s,{})) for s in passes},
        stationary={k:low_speed(rows,m,draws,eps) for k,m in groups.items()},
        middle_high='split_not_specified',donor=donor(rows,own,draws,eps,primary,passes))
