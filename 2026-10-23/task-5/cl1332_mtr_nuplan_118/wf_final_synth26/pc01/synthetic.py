"""Pure PC exercise. All observations self-generated. No workflow or fixture execution."""
from pathlib import Path
from types import ModuleType
import sys, hashlib, traceback, re, math
from contextlib import redirect_stdout, redirect_stderr
from dataclasses import replace
import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
def sha(data):
    return hashlib.sha256(data).hexdigest()
def eq(k,v,w):
    print(k,'observed',v,'expected',w,flush=True)
    if v!=w: raise AssertionError(k)
def near(k,v,w):
    print(k,'observed',v,'expected',w,flush=True)
    if not math.isclose(v,w,rel_tol=0,abs_tol=1e-9): raise AssertionError(k)
def rejects(k,fn,msg):
    try: fn()
    except ValueError as exc:
        eq(k,str(exc),msg)
        return
    raise AssertionError(k+' rejection absent')
def module(name,src=None,digest=None):
    m=ModuleType(name)
    sys.modules[name]=m
    parent,_,leaf=name.rpartition('.')
    if parent:setattr(sys.modules[parent],leaf,m)
    if src is None:
        m.__path__=[]
    else:
        data=src.read_bytes()
        eq(name,sha(data),digest)
        m.__file__=str(src)
        m.__package__=parent
        exec(compile(data,str(src),'exec'),m.__dict__)
    return m

def imports():
    paths={}
    for line in (HERE/'records/inventory.txt').read_text('utf-8').splitlines():
        if ' | sha | ' in line:
            key,_,name,h=line.split(' | ')
            paths[key]=(ROOT/name[3:],h)
    for k in ('wf','wf.r2','wf.secondary22','wf.cosine22'):module(k)
    for i,k in enumerate(('wf.r2.day_bands','wf.r2.stat_inference','wf.r2.postlabel_analysis',
                          'wf.secondary22.secondary_r2','wf.cosine22.bands','cosine4'),50):
        module(k,*paths['C'+str(i)])
    f=module('final_two',HERE/'final_two.py','2d0d751999ff776866046553520fc199b06d1c29fe38d632622953006ab2fc21')
    return f,sys.modules['wf.cosine22.bands'],sys.modules['cosine4']

def xy(a):
    return np.tile(np.array([a,0.],np.float64),(30,1))
def info(i,d,rec,excess=1):
    return dict(key=str(i),window_id='w'+str(i),city=B.day.CITIES[d%5],day='d'+str(d),
                recording='r'+str(rec),vehicle='car'+str(d),date='date'+str(d),excess=excess)
def repeated(a):
    return np.stack([xy(a)]*20)
def swaps(a,b):
    return np.stack([xy(a),xy(b)]+[xy(40)]*29)
def donor_cases():
    ids=tuple(i%2 for i in range(20))
    target=repeated(-1)
    bad=F.Draw('0',True,xy(0),swaps(2,4),ids,target,0.,2.)
    eq('all worse',F.forced_row(bad,ids),(-2.,0.))
    eq('J(C)=0',F.forced_row(replace(bad,targets=repeated(0)),ids),(-2.,0.))
    closed=replace(bad,acted=False,am=0.)
    eq('closed',F.forced_row(closed,ids),(0.,0.))
    empty=replace(bad,indices=(),targets=np.empty((0,30,2)),h_prime=None)
    eq('open no pool',F.forced_row(empty,()),(None,None))
    eq('closed no pool',F.forced_row(replace(empty,acted=False,am=0.),()),(0.,None))
    eq('short draw',F.forced_row(replace(empty,indices=ids[:19],targets=target[:19]),ids[:19]),(None,None))
    rejects('changed donor',lambda:F.forced_row(bad,ids[::-1]),'different donor draws')
    rejects('no legal change',lambda:F.forced_row(replace(bad,swaps=bad.swaps[:0]),ids),'open empty menu')
    rejects('wrong optional',lambda:F.forced_row(replace(bad,h_prime=2.),ids),'identity')
    twin=replace(bad,swaps=swaps(-1,1),targets=np.stack([xy(-1),xy(1)]*10),h_prime=1.,am=1.)
    eq('choose per draw',F.forced_row(twin,ids),(1.,1.))
    # True side uses the alternative positive target direction, not the donor direction.
    good=replace(twin,acted=False,am=0.,key='1')
    zero=replace(bad,swaps=swaps(0,2),am=0.)
    eq('true zero',F.forced_row(zero,ids),(0.,0.))
    meta=[info(0,0,0),info(1,0,0),info(2,0,1),info(3,1,2)]
    rows=[bad,good,replace(closed,key='2'),replace(twin,key='3')]
    def reduce(x):
        return F.forced(meta,{s:x for s in F.SEEDS},{s:[r.indices for r in x] for s in F.SEEDS},B)
    result=reduce(rows)
    # day0 rec0 (-2+0)/2, rec1 0; day1 +1
    for k in (*F.SEEDS,'shared3'):
        z=result[k]
        near(str(k)+' signed',z['AM_prime'],.25)
        near(str(k)+' denominator',z['ratio'],1/3)
        near(str(k)+' closed',z['closed_H'],.125)
        near(str(k)+' open',z['open_H'],.5)
    for v in (0.,-2.):
        z=reduce([replace(bad,am=v),good,rows[2],replace(bad,am=v,key='3')])['shared3']
        eq('nonpositive',z['ratio'],None)
        near('signed survives',z['AM_prime'],-1.25)
    z=reduce(rows[:3]+[replace(empty,key='3')])['shared3']
    eq('missing necessary day',(z['AM_prime'],z['open_H'],z['ratio']),(None,None,None))
    eq('counts',[z['support']['AM_prime'][k] for k in ('windows','recordings','days')],[3,2,1])
    z=reduce([replace(empty,acted=False,am=0.),*rows[1:]])['shared3']
    eq('different pools',z['differing_windows'],dict(AM_prime=0,H_prime=1))
    return result

A=(0,'X','I')
D=(1,'Y','I')
C=(2,'Z','I')
def native(p,delta,w,h,key='x',wid='w',reverse=False):
    order=list(delta)
    if reverse: order.reverse()
    return F.Native(key,wid,xy(p),{a:xy(p+delta[a]) for a in order},w,h)
def hands():
    s=native(4,{A:-4,D:2},A,4)
    t=native(3,{A:3,D:-3},D,3,reverse=True)
    first=F.split(s,t,xy(0),-3,-2)
    eq('Mss,Mts,Mst,Mtt=-6,-4,6,6',first,(1.,11.,10.,11.))
    eq('physical despite order',F.split(s,replace(t,menu=dict(reversed(list(t.menu.items())))),xy(0),-3,-2),first)
    rejects('changed physical id',lambda:F.split(s,replace(t,menu={A:xy(6),C:xy(0)}),xy(0),-3,-2),'physical support')
    rejects('wrong gain',lambda:F.split(s,t,xy(0),3,-2),'identity')
    b=F.split(native(1,{A:-1,D:-2},A,1),native(4,{A:-1,D:-6},D,2),xy(0),1,0)
    eq('Mss,Mts,Mst,Mtt=-1,1,-5,1',b,(4.,-2.,0.,2.))
    e=F.split(native(3,{A:-5,D:0},A,1),native(5,{A:-8,D:-5},D,5),xy(0),2,0)
    eq('negative error term',e,(-2.,6.,0.,6.))
    near('positive before mean',(first[2]+b[2])/2,5.)
    near('incorrect reversal separated',max(0.,(10.-4.)/2),3.)
    eq('double abstention',F.split(native(0,{},None,0),native(1,{},None,0),xy(0),0.,0.),(0.,0.,0.,0.))
    rejects('positive bound breach',lambda:F.pair_table([info(0,0,0)],[(1.,11.,12.,11.)],{},B,{}),'positive part bound')

def make():
    n=60
    meta=[info(i,i,i,int(i%11!=0)) for i in range(n)]
    valid=np.ones(n,bool)
    rep=np.array([m['excess']>0 for m in meta])
    ids=[m['window_id'] for m in meta]
    units=[(4,[-4,2,3],A),(3,[3,-3,1],D),(1,[4,7,-1],C)]
    seeds={s:[] for s in F.SEEDS}
    for i,m in enumerate(meta):
        for j,s in enumerate(F.SEEDS):
            p,ds,w=units[j]
            scale=1+i
            if i%13==0: p,w=0,None
            sign=-1 if j==2 and i%3==0 else 1
            if not rep[i]:w=None
            menu={k:v*scale*sign for k,v in zip((A,D,C),ds)}
            menu.update({(a,'out'+str(a),'I'):50*scale*sign for a in range(3,31)})
            seeds[s].append(native(p*scale*sign,menu if rep[i] else {},w,
                                   p*scale if w else 0,m['key'],ids[i],j==1))
    def g(l,r):
        return [0. if a.winner is None else abs(b.p[0,0])-abs(b.menu[a.winner][0,0])
                for a,b in zip(l,r)]
    data={}
    for s,t in F.PAIRS:
        u,v=seeds[s],seeds[t]
        co={i:float(np.sign(u[i].p[0,0]*v[i].p[0,0])) for i in range(n)
            if rep[i] and u[i].p[0,0] and v[i].p[0,0]}
        bins=V.partition(valid,rep,ids,co)
        data[s,t]=(u,v,[xy(0)]*n,g(u,v),g(v,u),bins)
    daily=B.daily(meta,np.ones(n),valid)
    bindings=B.v2.allocate([daily.rows])
    return meta,data,bindings

def cases():
    calls=[]
    eq('no primary',F.after_primary(False,lambda:calls.append(1),lambda:calls.append(2)),None)
    eq('no calls',calls,[])
    hands()
    meta,data,bind=make()
    blob=lambda: [(b.bundle.sha256,sha(b''.join(x.tobytes() for x in b.bundle.indices.values())))
                  for b in bind.values()]
    before=blob()
    get=lambda:F.bilateral(meta,data,B,bind)
    got=F.after_primary(True,donor_cases,get)
    eq('pair count',len(got['bilateral']['pairs']),3)
    values=got['bilateral']
    for key,v in values['pairs'].items():
        for mode,arr in data[key][-1].items():
            cells=v['groups'][mode]
            eq('group sizes '+str((key,mode)),[x['support']['windows'] for x in cells],
               [int((arr==j).sum()) for j in range(5)])
            for k in ('D_e','D_delta'):
                near('recombined '+k,sum(x[k] for x in cells),v['amounts'][k]['point'])
    for k in ('D_e','D_delta'):
        amounts=[a['amounts'][k] for a in values['pairs'].values()]
        near('daily pooled '+k,values['shared3'][k]['point'],sum(x['point'] for x in amounts)/3)
        for item in amounts+[values['shared3'][k]]:
            eq('original index',item['day']['index_sha256'],before[0][0])
            eq('both bands '+k,(item['day']['usable'],item['cluster']['usable']),(True,True))
            print('synthetic',k,item['point'],[(item[j]['low'],item[j]['high']) for j in ('day','cluster')])
    partial=F.bilateral(meta,{**data,F.PAIRS[0]:None},B,bind)
    eq('missing pair',partial['shared3'],dict(reason='missing pair'))
    eq('independent pairs',partial['pairs'][F.PAIRS[1]]==values['pairs'][F.PAIRS[1]],True)
    def fail(): raise ArithmeticError('synthetic')
    for n in range(2):
        jobs=[lambda:got['forced'],lambda:got['bilateral']]
        jobs[n]=fail
        names=['forced','bilateral']
        isolated=F.after_primary(True,*jobs)
        eq('fault',isolated[names[n]]['status'],'unavailable')
        eq('sibling preserved',isolated[names[1-n]]==got[names[1-n]],True)
    eq('unchanged index',blob(),before)
    print('SYNTHETIC ONLY END')

if __name__=='__main__':
    with (HERE/'records/synthetic.txt').open('x',encoding='utf-8') as stream,redirect_stdout(stream),redirect_stderr(stream):
        try:
            F,B,V=imports()
            cases()
        except Exception:
            traceback.print_exc()
            raise
