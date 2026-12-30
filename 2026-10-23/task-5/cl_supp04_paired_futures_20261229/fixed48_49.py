"""Only SUPP04 48 and 49. Synthetic tables at the prior/residual interface. No world or fitting."""
from pathlib import Path
import math, sys, hashlib, time
from types import SimpleNamespace as NS
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
import paired_b3 as B
from pending04 import log,close,same

# Unchanged signed grid and arithmetic allowance from plan C.
K=frozenset([0])
j=13
cfg=dict(alpha=10.,lam=1.,par=j,kappa=1,tau=0.)
EPS=1e-8
codes=np.array([[1,2,3,4,5],[3,5,4,1,2],[4,2,1,3,5]])-1
groups=np.array([0,1,0,0,2])
menus=np.array([[2,5],[1,5],[1,12],[-1,-12],[2,5]])
prior=np.array([0,4,0,-4,4])
target=np.array([6,6,6,-6,6])
moves=np.array([[5,2,5,2],[1,5,5,5],[1,1,1,1],[-1,-1,-1,-1],[2,2,5,5]])
flags=np.array([[1,0],[1,1],[1,0],[0,1],[1,1]],dtype=bool)
scores=np.array([[3,-402/603],[1/201,611/603],[1,-201/603],[-1,201/603],[2/201,611/603]])
cols=('scoring','shape','question1','change','gate','question2','shape_limit','second_limit')
ledger=np.array([[-3,3,0,3,2,5,3,5],[0,-4,-4,-4,0,-4,4,4],[0,0,0,0,1,1,0,1],
                 [0,0,0,0,-1,-1,0,1],[-3,0,-3,-3,0,-3,0,3]])
recv=np.arange(5)
N=5+3*402
keys=['unit-%02d'%r for r in recv]
def bind():
    for f,h in [
        ('base.py','c9f7af7aad8e3eed421cd7161712e1ac8a922a3c71917ad1314c18cf2816f6fa'),
        ('Kernel.cs','fa5dc7ae375a2b9e4c89bfcf7e94021f7e456439ea7885395d795616c976bdfd'),
        ('worker.ps1','677305f4a593485ba353e88258346e6d53c8234b2c1b783c2b1a8fc66e627529'),
        ('records/fit.tsv','6b996a7f022fd3481c5f6b9a192783a285b1a1b73d4520a7a6b17952f9c68f63'),
        ('paired_b3.py','da01e83ee6ec089343ef617c8a6c91de05d62dd49d8f25f29c176d9a60cb708c'),
        ('pending04.py','6fa1e73e625a71bb271d07fe90078b86f67d288ebd5a4758d993ea23161e7bbe'),
        ('planC.md','6d24ef3b654e56d2a8685568b1aa57449c2bf73cee349851cc392f3a193e28ac'),
        ('fixed_inputs.md','816cf6fabf4e42b4eac19dfe39c16dd093509af7674e9fb2643caa97cd938d3e'),
        ('records/fixed/scope.txt','f4deba7971e15b85a2f667b2fc233f97e140536a996b89f911b92f24153f7171'),
        ('records/b3/coverage.txt','178c5d8476868e38e0a74602a8bb2455005d3b4218ec7fc8d3c64de9d7432174')]:
        got=B.filehash(root/f)
        log('binding',f,got,h,got==h)
    B.bind(['fixed48_49.py','fixed_plan.md'])
    log(48,'grid pair',B.PAR[j],(10.,1.),B.PAR[j]==(10.,1.))

def field(v,unit,last=0):
    a=np.asarray(v)
    z=np.zeros(a.shape+(30,2))
    z[...,:24,0]=a[...,None]*unit
    z[...,24:,0]=np.asarray(last)[...,None]*unit
    return z

class Supplied(B.Cross):
    """Fixed post-fit arrays. Inherit the binding's exact indices and nearest ordering."""
    def __init__(self,code,unit):
        names=keys+['donor-%d-%03d'%(g,t) for g in range(3) for t in range(402)]
        fold=np.r_[np.zeros(5,int),1+np.arange(1206)%4]
        d=NS(n=N,window_id=names,repl=np.ones(N,bool),fold=fold,
             v0=10.+10.*np.r_[groups,np.repeat(np.arange(3),402)])
        acts={i:dict(kind=np.array([0,2,2]),Y=field([0,*menus[k]],unit)) for i,k in enumerate(code)}
        self.z=NS(d=d,acts=acts,donor=np.full(N,-1,int))
        self.rank=np.argsort(np.argsort(np.asarray(names)))
        self.train={K:fold!=0}
        t=np.arange(1206)
        first=np.where(t<402,4,np.where(t%201<100,-8,0))
        last=np.where(t%402<101,2,3)
        self.R={K:-np.concatenate([field(target[code],unit),field(first+1,unit,last+1)])}
        self.pred={(0,10.):np.concatenate([-field(prior[code],unit),np.zeros((1206,30,2))])}
        self.donors=-field(np.ones(N),unit,1)
    def donor_pred(self,k,al):
        assert k==K and al==10.
        return self.donors

class Capture:
    """Keep the actual common and pool arguments at the CPU boundary, unchanged."""
    def __init__(self,eng):
        self.eng=eng
        self.calls=[]
        self.centers=[]
    def median(self,cloud):
        result=self.eng.median(cloud)
        self.centers.append((cloud.copy(),result.copy()))
        return result
    def score(self,packed,p,errors,group,both=True):
        self.calls.append((packed,p.copy(),errors.copy(),group.copy(),both))
        return self.eng.score(packed,p,errors,group,both)

def evaluate(c,eng):
    # Feed only the single named parameter to the original fixed-grid scoring kernel.
    data,order=B.block(c,eng,K,recv,[B.PAR[j]])
    menu=np.stack([B.deltas(c.z,i) for i in recv])
    u=-c.R[K][recv]
    out=B.blank(N)
    out.chosen=[[cfg.copy()]]
    win=B.table(N)
    win.med={j:data[:,0,0,6:].reshape(5,30,2)}
    win.sc[1,j,recv]=data[:,0,0,1]
    aux={}
    for side,name in enumerate(('F1','F1_101')):
        block=data[:,0,side]
        index=block[:,3].astype(np.int64)
        action=menu[recv,index]
        center=block[:,6:].reshape(5,30,2)
        raw=B.Q.corr_gain(-u,-action)
        qgain,on=B.W.gated(raw,block[:,0],cfg['tau'])
        rgain,_=B.W.gated(B.Q.corr_gain(-u,-center),block[:,1],cfg['tau'])
        # Fixed-pair columns are required by bands and discarded from the conclusions.
        aux[name]=qgain-rgain
        if side==0:
            out.idx[0,recv]=index
            out.action[0,recv]=action
            out.score[0,recv]=block[:,0]
            out.raw[0,recv]=raw
            out.act[0,recv]=on
            out.gain[0,recv]=qgain
            out.gain[1,recv]=rgain
    trace=Capture(eng)
    ix,ch,desc=B.companion(c,trace,0,out,None,win)
    same(48,'receiver order',ix,recv)
    return NS(ch=ch,desc=desc,trace=trace,out=out,order=order,aux=aux)

def independent(code,unit):
    # Independent rational scalar reference. Never call the implementation for an expected result.
    block=[-8]*100+[0]*101
    bank=[4]*402+block*4
    tail=([2]*101+[3]*301)*3
    local=[4]*402+[0]*804
    mixed=[0]*402+block*4
    final=([-1]*101+[0]*301)*3
    refbank=field(bank,unit,tail)
    centers=field(local,unit,2)
    shared=field(mixed,unit,final)
    m=field(np.where(groups==0,4,0)+prior[code],unit,2)
    p=field(prior[code],unit)
    expected=[]
    for i,k in enumerate(code):
        a,b=menus[k]
        x=int(prior[k])+(4 if groups[i]==0 else 0)
        def best(shift,cloud):
            def total(d):
                return sum(abs(shift+z)-abs(shift+z-int(d)) for z in cloud)
            sa,sb=total(a),total(b)
            return (0 if sa>=sb else 1),max(sa,sb)*unit*800/len(cloud)
        q,qs=best(int(prior[k]),[4]*201 if groups[i]==0 else block)
        common,cs=best(x,mixed)
        near=int(abs(a-x)>abs(b-x))
        pool,ps=best(int(prior[k]),bank)
        expected.append((q,common,near,pool,qs,cs,ps))
    ref=np.array(expected)
    return NS(bank=refbank,centers=centers,shared=shared,p=p,m=m,ids=ref[:,:4].T.astype(np.int64),score=ref[:,4:])

def check48(slot,code,unit,v):
    r=independent(code,unit)
    tag='slot '+str(slot)+' '
    desc=v.desc
    out=v.out
    meta=(len(v.trace.calls),len(v.trace.centers),out.chosen[0][0])
    log(48,tag+'parameters and trace',meta,(2,2,cfg),meta==(2,2,cfg))
    order=5+402*groups[:,None]+np.arange(201)
    same(48,tag+'201 donor ordering',v.order,order)
    same(48,tag+'center of Q',desc['x'],r.m)
    same(48,tag+'donor-local medians',v.trace.centers[0][1],r.centers[::402])
    same(48,tag+'mixed before pivot',v.trace.centers[1][0][0],r.bank-r.centers)
    pivot=field([0],unit,1)
    same(48,tag+'mixed median',v.trace.centers[1][1],pivot)
    for idx,(packed,p,errors,g,both) in enumerate(v.trace.calls):
        label=tag+('shared' if idx==0 else 'pool')
        cuts,m=packed
        same(48,label+' menu rows',m,field(menus[code].reshape(-1),unit))
        same(48,label+' menu offsets',cuts,np.array([0,2,2,4,4,6,6,8,8,10,10],np.int32))
        same(48,label+' shifts',p[:,0],r.m if idx==0 else r.p)
        same(48,label+' one group',g,np.zeros(5,np.int32))
        same(48,label+' actual bytes',errors,(r.shared if idx==0 else r.bank)[None,None])
        log(48,label+' scoring mode',both,False,both is False)
    expect=hashlib.sha256(r.shared.tobytes()).hexdigest()
    log(48,tag+'common hash for all five',desc['shared'],expect,desc['shared']==expect)
    if slot==0:
        # One local centering coordinate is wrong. The global pivot stays zero on this frame.
        bad=r.centers.copy()
        bad[0,0,0]-=1/64
        wrong=(r.bank-bad)-pivot[0]
        count=np.count_nonzero(wrong!=r.shared)
        log(48,'one changed coordinate',count,1,count==1)
        same(48,'negative centering',v.trace.calls[0][2][0,0],wrong,False)
        unequal=desc['shared']!=hashlib.sha256(wrong.tobytes()).hexdigest()
        log(48,'negative hash rejected',unequal,True,unequal)
    same(48,tag+'Q common nearest pool ordinals',desc['keys'],r.ids)
    chosen=menus[code][recv[:,None],desc['keys'].T]
    print(48,tag+'moves observed',chosen.tolist(),'expected',moves[code].tolist())
    same(48,tag+'hand moves',chosen,moves[code])
    observed=np.stack([out.score[0,recv],desc['cs'][:,0],desc['ps'][:,0]],axis=1)
    print(48,tag+'scores mm observed',observed.tolist(),'expected',r.score.tolist())
    close(48,tag+'direct scalar score',observed,r.score,EPS)
    close(48,tag+'hand scores',observed[:,[0,2]],scores[code]*(800*unit),EPS)
    seen=np.stack([out.act[0,recv],desc['Ap']],axis=1)
    print(48,tag+'gate pair observed',seen.tolist(),'expected',flags[code].tolist())
    same(48,tag+'own gates',seen,flags[code])
    same(48,tag+'strict tau zero',observed[:,[0,2]]>0,seen)
    same(48,tag+'all fixed kappa',v.ch['kappaQ'],np.ones_like(v.ch['kappaQ']))
    # In both B and C, the nearest move would fail the local gate but the Q flag is true.
    same(48,tag+'nearest would miss gate',v.ch['near_off'],groups!=0)
    print(48,tag+'common byte size',r.shared.nbytes,'raw shared hash',expect)
    return chosen,seen

def metrics(a):
    score,shape,one,change,gate,two,b1,b2=a.T
    return np.column_stack([abs(score+shape-one),abs(change+gate-two),abs(shape)-b1,abs(two)-b2])
def check49(label,actual,expected):
    for i,name in enumerate(cols):
        close(49,label+' '+name,actual[:,i],expected[:,i],EPS)
    gap=metrics(actual)
    for i,name in enumerate(('sum one','sum two','shape excess','second excess')):
        maximum=float(np.max(gap[:,i]))
        log(49,label+' '+name,maximum,'<= 1e-8 mm',maximum<=EPS)
    print(49,label,'rows',len(actual),'positive bound counts',np.count_nonzero(actual[:,6:]>0,axis=0).tolist(),
          'minima',actual[:,6:].min(axis=0).tolist(),'maxima',actual[:,6:].max(axis=0).tolist())
def cell(slot,eng):
    code=codes[slot]
    unit=2**slot/8.
    c=Supplied(code,unit)
    v=evaluate(c,eng)
    chosen,seen=check48(slot,code,unit,v)
    observed=np.column_stack([v.ch[name] for name in cols])
    oracle=ledger[code]*(800*unit)
    print(49,'slot',slot,'columns',cols,'observed',observed.tolist(),'expected',oracle.tolist())
    check49('windows '+str(slot),observed,oracle)
    if slot==0:
        for i in (2,3):
            # Omit Ap only in this row of the bound, applying Q's flag to both actions.
            bad=observed.copy()
            bad[i,7]=float(seen[i,0])*abs(chosen[i,0]-chosen[i,3])*800*unit
            broken=metrics(bad)[:,3]
            changed=np.flatnonzero(broken>EPS).tolist()
            log(49,'negative missing pool flag row '+str(i),(changed,bad[i,7],broken[i]),([i],0,100),
                changed==[i] and bad[i,7]==0 and abs(broken[i]-100)<=EPS)
    values={name:v.ch[name] for name in cols}
    values.update(v.aux)
    return NS(stats=values,keys=B.common.ids_digest(keys),repl=np.ones(5,bool)),observed,oracle

def resample(cells,observed,oracle):
    # The library uses counts. The independent side uses scalar sums and the literal scene indices.
    got=B.bands(cells)
    rows=np.random.Generator(np.random.PCG64(20261115)).integers(0,5,(2000,5))
    digest=hashlib.sha256(rows.tobytes()).hexdigest()
    log(49,'draw key order',got.draw,digest,got.draw==digest)
    ix=np.vstack([recv,rows])
    seedmean=[[math.fsum(float(x[i,jj]) for x in oracle)/3 for jj in range(8)] for i in recv]
    expected=np.array([[math.fsum(seedmean[i][jj] for i in row)/5 for jj in range(8)] for row in ix])
    limits=np.asarray(seedmean)[:,6:]*3/100
    close(49,'hand key limits x 3 / 100',limits,[[3,11],[20,26],[12,23],[6,15],[8,23]],EPS)
    close(49,'paired denominators',got.denom,np.full(2001,5.),0.)
    raw=dict(draws=rows,ids=np.asarray(keys),codes=codes+1,cols=np.asarray(cols),
             windows=observed,reference_windows=oracle,reference_replicates=expected)
    print(49,'columns',cols,'hand expected seed-first point mm',expected[0].tolist())
    for name,batch in [('replaceable',got.rep),('all',got.allrep)]:
        actual=np.column_stack([batch[k] for k in cols])
        print(49,name,'observed point mm',actual[0].tolist())
        check49(name+' point and draws',actual,expected)
        hits=(actual[1:,6:]>0).sum(axis=0).tolist()
        log(49,name+' positive bounds in draws',hits,[2000,2000],hits==[2000,2000])
        raw[name]=actual
    bad=raw['replaceable'].copy()
    bad[1,5]+=1.0
    err=metrics(bad)[:,1]
    ids=np.flatnonzero(err>EPS).tolist()
    log(49,'negative one draw +1 mm',(ids,err[1]),([1],1.),ids==[1] and abs(err[1]-1.)<=EPS)
    raw['one_wrong_total']=bad
    dest=root/'records/fixed/paired.npz'
    with dest.open('xb') as f:np.savez_compressed(f,**raw)
    print('saved raw',dest,B.filehash(dest))

def main():
    start=time.perf_counter()
    bind()
    B.say('BEGIN supplemental fixed inputs 48 and 49 only',cfg)
    with B.Engine() as eng:
        values=[cell(i,eng) for i in range(3)]
    cells,observed,oracle=zip(*values)
    resample(cells,np.stack(observed),np.stack(oracle))
    B.say('COMPLETE fixed 48 and 49','seconds',time.perf_counter()-start,'source',B.filehash(Path(__file__)),
          'plan',B.filehash(root/'fixed_plan.md'))
if __name__=='__main__':main()
