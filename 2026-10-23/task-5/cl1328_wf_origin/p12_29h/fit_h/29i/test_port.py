"""New port only. In-memory constructed fold packets, not a repeat of original fitting."""
import ast
from dataclasses import dataclass
from types import SimpleNamespace as NS
import hashlib, importlib
from pathlib import Path
import sys
import numpy as np

D=Path(__file__).resolve().parent
T=D.parents[3]
SRC=[["cl1328_wf_origin/p12_29h/wf29h.py","9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f"],["cl1328_wf_origin/p12_29h/wire29h.py","b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"],["cl1328_wf_origin/p12_29h/fit_h/kernels.py","2a4c242db5a662925edef40396f05ff8aba94cfc1697649e0e769f5d1dc4eba9"],["cl1328_wf_origin/p12_29h/fit_h/prepare_h.py","bc2b8967fd29d454370f4093b01d3fddb2f1425fd022114a6b39228244d0ea75"],["cl1328_wf_origin/p12_29h/fit_h/choose_h.py","e3fb02498a43adce10c34e4521acaf30537f11f8fbfc3f87a252839e924d7d28"],["cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py","78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae"],["cl1329_keyan11/primary_29a/shared/shared_target.py","1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"],["cl1329_keyan11/primary_29a/block_29g/blocks_29g.py","f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"],["cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py","d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"]]
MOD=[["port_i.py","327040f12837c77ba4f56154c6d0945e01831bc08646522fe49332e8e27ed98c"]]
def ck(label,want,got):
    same=want==got
    print(label,'expected',want,'observed',got,'MATCH' if same else 'HOLD',file=o,flush=True)
    if not same:raise SystemExit(2)
def fails(label,reason,fn):
    text='NO_REFUSAL'
    try:fn()
    except ValueError as e:text=str(e)
    ck(label,reason,text)
def definitions(which,names):
    mod=ast.parse((T/SRC[which][0]).read_bytes())
    body=[n for n in mod.body if isinstance(n,(ast.ClassDef,ast.FunctionDef)) and n.name in names]
    ck('bound pure functions',sorted(names),sorted(n.name for n in body))
    return ast.Module(body=body,type_ignores=[])

def import_port():
    for parent,rows in ((T,SRC),(D,MOD)):
        for name,h in rows:ck(Path(name).name,h,hashlib.sha256((parent/name).read_bytes()).hexdigest())
    sys.path.insert(0,str(D.parents[2]))
    port=importlib.import_module('p12_29h.fit_h.29i.port_i')
    ck('origin',True,Path(port.__file__).resolve()==D/'port_i.py')
    # Compile only the pure common-side consumer definitions on the fixture.
    env=dict(np=np,dataclass=dataclass,TAGS=('06','07','08'),object_sentinel=object(),
             blocks=NS(GRID=(1,2,3,5,7,10,15,20)),__name__='__main__')
    for i,names in [(6,('Window','_fixed')),(5,('need','field','mask','check_arm','Outer','align')),
                    (8,('bind',))]:
        exec(compile(definitions(i,names),'pure_consumer','exec'),env)
    return port,NS(**env)

def run():
    p,link=import_port()
    def plane(u,v):
        return link._fixed(np.tile(np.array([u,v],dtype=np.float64),(30,1)))
    zero=plane(0,0)
    step=plane(3,4)
    Z=plane(18,24)
    keys=('sA','sB','sC')
    bank=tuple((key,'anchor'+str(i),Z) for i,key in enumerate(keys))
    rows=tuple(NS(key=key,fold=i,positions=(32,33) if i!=1 else (),
                  actions=(('out','a'),('out','b')) if i!=1 else (),
                  delta=np.array([step,step]) if i!=1 else np.empty((0,30,2)))
               for i,key in enumerate(keys))
    cell=NS(keys=keys,records=(rows,)*3,live=(0,2))
    source=np.array([0,-1,2])
    act=np.array([True,False,True])
    delta=np.array([step,zero,step])
    s=NS(prior_mm=delta,source=source,j=np.array([0,-1,0]),position=np.array([32,-1,32]),
         actions=(('out','a'),None,('out','a')),raw_mm=delta,score=np.array([5.,np.nan,5.]),
         move_mm=delta,act=act)
    cg=NS(act=np.zeros(3,dtype=bool),raw_mm=np.array([step,zero,step]))
    n=NS(act=cg.act.copy(),move_mm=np.zeros_like(delta))
    achoices={'CG':{'alpha':10.,'lam':.5},'S':{'alpha':1e5,'lam':1.5,'tau':4.}}
    dev=NS(fold=np.arange(3),n=3)
    seeds={t:NS(rows=rows,cal_mm=np.array([plane(6,8)]*3)) for t in link.TAGS}
    prep=NS(seeds=seeds,bank=bank,dev=dev,strata={},train={})
    folds=[]
    for tag in link.TAGS:
        for a in range(5):
            mask=dev.fold!=a
            prep.strata[frozenset({a})]=np.array([2,4,8])
            prep.train[frozenset({a})]=mask & act
            folds.append(NS(tag=tag,outer=a,arms={'CG':cg,'N6':n,'S':s},keep=mask,
                            choices=achoices,u_mm=np.array([step]*3)))
    def ready(c,b):
        if c is not cell or b is not bank:raise ValueError('wrong inputs')
        return prep
    # Only the two earlier upstream steps are stubbed. No prior workflow is run.
    p.prep=NS(prepare=ready,TAGS=link.TAGS)
    p.choose=NS(iter_folds=lambda arg:iter(folds))
    fit=p.AttachedFit()
    seq=[]
    links=[[],[],[]]
    collected=[[],[],[]]
    for b in link.align(cell,bank,fit):
        i=len(seq)
        seq.append((b.seed,b.a))
        old,f=fit.current(b)
        ck('current '+str(i),True,old is prep and f is folds[i])
        ck('full axis '+str(i),True,len(b.windows)==3 and all(x.target is Z for x in b.windows))
        ck('empty '+str(i),True,b.arms[1] is None and not b.train[1]['F0']
           and b.utility[1]['F0']==(b.a!=1))
        ck('support '+str(i),tuple(t for t in (0,2) if t!=b.a),b.training('F0',1))
        ck('speed '+str(i),(2,4,8),b.speed)
        for t,w in enumerate(b.windows):
            want=(6.,8.) if b.a==t else (15.,20.)
            ck('cal '+str((i,t)),True,np.array_equal(w.cal,plane(*want)))
        h=b.arms[0]
        ck('pre-gate '+str(i),(1,3,5,15,False,False,True,0,5.),
           tuple(h[k] for k in ('rg','rs','cg10','s10','cg','nh','s_on','pick','score')))
        ck('vectors '+str(i),True,np.array_equal(h['pg'],step) and np.array_equal(h['s'],step)
           and not h['n6'].any() and not h['ps'].flags.writeable)
        for t in b.held:
            w=b.windows[t]
            links[b.seed].append(w)
            collected[b.seed].append(NS(seed=b.seed,scene=w.key,fold=w.fold,u=w.u,speed=b.speed[t],**b.arms[t]))
    ck('seed/fold order',[(j,a) for j in range(3) for a in range(5)],seq)
    link.bind(cell,bank,tuple(r for group in collected for r in group),links)
    ck('held union',[2,2,2],[len(v) for v in links])
    fails('after retirement','WF_NO_FOLD',lambda:fit.current(b))
    # Each counterexample changes only the stated component.
    def packet():return p.packet(prep,folds[0])
    mutate=rows[0].delta.copy()
    mutate[0]=step
    mutate[1]=step
    raw=s.score
    s.score=np.array([4.,np.nan,5.])
    fails('native score at tau','WF_ORIGINAL_GATE',packet)
    s.score=raw
    s.position[0]=33
    fails('moved physical row','WF_POSITION',packet)
    s.position[0]=32
    old=rows[0].delta
    # Change the unselected alternative only. Prior (4, 4), old menu both (3,4).
    # For the positive case, meter and common select row zero.
    s.prior_mm=s.prior_mm.copy()
    s.prior_mm[0]=plane(4,4)
    s.score[0]=float(np.hypot(4.,4.)-1.)
    ck('unchanged first',0,packet()[2][0]['arms']['pick'])
    mutate[1]=plane(4,4)
    rows[0].delta=mutate
    fails('different mm winner','WF_COMMON_WINNER',packet)
    rows[0].delta=old
    s.prior_mm[0]=step
    s.score[0]=5.
    s.j[1]=0
    fails('phantom S row','WF_EMPTY',packet)
    s.j[1]=-1
    prep.train[frozenset({0})][1]=True
    fails('train empty row','WF_SUPPORT',packet)
    print('RESULT: PASS',file=o)

with (D/'records/port.txt').open('x',encoding='utf8',newline='\n') as o:run()
