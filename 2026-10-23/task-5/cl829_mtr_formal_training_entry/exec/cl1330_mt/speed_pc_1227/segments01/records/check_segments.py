from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[4]
mt=home.parent.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

from types import ModuleType
from dataclasses import replace
from copy import deepcopy
import numpy as np

def module(name,path,want):
    code=path.read_bytes()
    ck(name+' bytes',sha(code),want)
    mod=ModuleType(name)
    mod.__file__=str(path)
    exec(compile(code,str(path),'exec'),mod.__dict__)
    return mod
p=module('post',mt/'postjoint_pc_1227'/'post27.py','527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af')
q=module('segments',home/'segments.py','2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09')
def no(tag,fn,reason):
    got='accepted'
    try:fn()
    except q.Stop as e:got=str(e)
    ck('negative '+tag,got,reason)
def small(a,b):
    return bool(np.allclose(a,b,rtol=0,atol=1e-12))
def pin(M):
    M.flags.writeable=False
    return hashlib.sha256(M.tobytes(order='C')).digest()
def argflow(keys,speed,draws,delta,old):
    f=p.folds_of(keys)
    own=np.ones(len(keys),dtype=bool)
    r=p.Roster(keys,p.ids_digest(keys),sha(b'index'),f,own,keys,speed)
    part=p.partition(r)
    sig=q.SameBatch(r.order_sha256,r.index,p.SEEDS,part[3],pin(draws))
    return dict(post=p,roster=r,part=part,binding=sig,passers=p.SEEDS,delta_mm=delta,
                draws=draws,old_p10=old,eps=1e-12)
def parent(n,contribution):
    return {'groups':{'rest':{'D1':{'n':n},'contribution':contribution}},'I':'kept-I','R':'kept-R'}
bins=[[] for _ in range(5)]
i=0
while min(map(len,bins))<10:
    i+=1
    w='segments-'+str(i)
    fold=int(hashlib.sha256(('womd-fold-v1|'+w).encode()).hexdigest(),16)%5
    if len(bins[fold])<10:bins[fold].append(w)
keys=tuple(x for group in bins for x in group)
n=len(keys)
speed=np.tile(np.arange(10,dtype=np.float64),5)
speed[7]=6.
# Fold zero's OTHER folds give 6 + 0.3*(7 - 6). For other folds the tie spans the cut.
lo=[10*k+j for k in range(5) for j in (0,1,2)]
mi=[3,4,5,6,7]+[10*k+j for k in range(1,5) for j in (3,4,5)]
hi=[i for i in range(n) if i not in lo+mi]
ck('hand counts',(len(lo),len(mi),len(hi)),(15,17,18))
delta=np.zeros(n,dtype=np.float64)
delta[mi]=-18
delta[hi]=17
delta[mi[:2]]=[-20,-16]
delta[hi[:2]]=[14,20]
delta[lo]=7
# Input to the appendix is already averaged over passers, not a flattened seed pool.
delta=p.mean_seed([delta-3,delta+1,delta+2])
delta.flags.writeable=False
blocks=[list(range(n)),[mi[0]]*3+[mi[1]]+[hi[0]]*2+[hi[1]]*4+[lo[0]]*40,
        [mi[1]]*3+[hi[0]]*5+[lo[0]]*42,[mi[0]]*7+[hi[1]]*4+[lo[0]]*39]
M=np.tile(np.array(blocks,dtype=np.int16),(5000,1))
orig={'stationary':{'P10':parent(35,0.),'near_stationary':{'left':'unchanged'}},'other':'kept'}
snapshot=deepcopy(orig)
args=argflow(keys,speed,M,delta,orig['stationary']['P10'])
part=args['part']
m,h,cuts=q.split(args['roster'],part,args['binding'])
ck('fold seven threshold hand check',small(cuts,[6.3,6.,6.,6.,6.]),True)
ck('middle exact support',np.flatnonzero(m).tolist(),mi)
ck('high incl ties',np.flatnonzero(h).tolist(),hi)
ck('v6 at fold zero versus v7 elsewhere',(int(part[2][6]),int(part[2][16])),(6,7))
ck('same remainder',np.array_equal(m|h,~part[4]['P10']),True)
ck('unchanged value of fixed mask',np.array_equal(part[4]['near_stationary'],speed<.05),True)
# The comparator below indexes each draw directly, independent of C505's counts implementation.
def direct(M,ix):
    select=np.isin(M,ix)
    counts=select.sum(axis=1)
    totals=np.where(select,delta[M],0.).sum(axis=1)
    return counts,totals
counts,totals=[np.column_stack(x) for x in zip(*(direct(M,ix) for ix in (mi,hi,mi+hi)))]
ck('first four multiplicities',counts[:4,:2].tolist(),[[17,18],[4,6],[3,5],[7,4]])
ck('middle first four direct means',(totals[:4,0]/counts[:4,0]).tolist(),[-18.,-19.,-16.,-20.])
ck('high first four direct means',(totals[:4,1]/counts[:4,1]).tolist(),[17.,18.,14.,20.])
answer=q.appendix(**args)
ck('seventh by fold and units',small(list(answer['seventh_cut_mps_by_fold'].values()),cuts),True)
for j,(key,want) in enumerate((('v3_v6',(17,-18.,[-20.,-16.],-306/50)),('v7_v9',(18,17.,[14.,20.],306/50)))):
    v=answer[key]
    ck(key+' n, mean, band, contribution',(v['n'],v['point'],v['A95'],v['contribution_full_mm']),want)
    ck(key+' same paired quantiles',small(v['A95'],np.quantile(totals[:,j]/counts[:,j],[.025,.975])),True)
ck('same signed remainder',sum(answer[k]['contribution_full_mm'] for k in ('v3_v6','v7_v9')),0.)
ck('other summary unchanged',orig,snapshot)
ck('same draw bytes',q.draw_signature(M),args['binding'].matrix)
def swap(**kw):
    return q.appendix(**dict(args,**kw))
bad=part[2].copy()
bad[6]=7
no('adjacent layer',lambda:swap(part=(*part[:2],bad,*part[3:])),'layer')
cs=part[3]
swapped=(cs[1],cs[0],*cs[2:])
no('wrong fold grid',lambda:swap(part=(*part[:3],swapped,part[4])),'cut-identity')
other=M.copy()
other[-1,-1]=hi[0]
other.flags.writeable=False
no('different draws',lambda:swap(draws=other),'draw-order')
no('mean sum as contribution',lambda:swap(old_p10=parent(35,-1.)),'contribution')
no('one omitted window',lambda:swap(old_p10=parent(34,0.)),'count')
wrong=counts.copy()
wrong[1,0]=17
no('point denominator used for repeat draw',lambda:q.validate(wrong,totals,counts,50,1e-12),'mass')
# One empty draw does not erase the observed group mean.
empty=M.copy()
empty[0]=hi[0]
other_args=argflow(keys,speed,empty,delta,orig['stationary']['P10'])
v=q.appendix(**other_args)
ck('empty draw only',v['v3_v6'],dict(point=-18.,n=17,A95=None,missing='empty_draw',contribution_full_mm=-306/50))
ck('other support unaffected',v['v7_v9']['A95'],[14.,20.])
empty_args=argflow(keys,np.zeros(n),M,delta,parent(50,float(delta.sum())/50))
absent=q.appendix(**empty_args)
ck('empty segment',absent['v3_v6'],dict(point=None,n=0,A95=None,missing='empty_support',contribution_full_mm=0.))
ck('other segment covers all',absent['v7_v9']['n'],50)
ck('original summary still unchanged',orig,snapshot)
ck('post after',sha(Path(p.__file__).read_bytes()),'527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af')
ck('candidate after',sha(Path(q.__file__).read_bytes()),'2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09')
ck('after',sha(src.read_bytes()),sys.argv[1])
say('Artificial support and four controlled repeated rows only. No RNG, no host, no archived output or actual input.')
say('RESULT: PASS')
