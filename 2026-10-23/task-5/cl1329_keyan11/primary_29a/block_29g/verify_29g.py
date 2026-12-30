from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import sys
from dataclasses import replace
from fractions import Fraction as Q
import numpy as np
targets=[["cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py","6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"],["cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py","377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"],["cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py","2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"],["cl1329_keyan11/primary_29a/block_29g/blocks_29g.py","f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"],["cl1329_keyan11/primary_29a/block_29g/reduce_29g.py","596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"]]
for p,h in targets:read(T/p,h)
sys.path[:0]=list(dict.fromkeys(str((T/p).parent) for p,h in targets))
import book16,exact16,plane_29d as plane,blocks_29g as m,reduce_29g as d
for mod,(p,h) in zip((book16,exact16,plane,m,d),targets):
    ck('origin '+mod.__name__,Path(mod.__file__).resolve(),T/p)


def reject(name,func,reason):
    try:func()
    except ValueError as e:got=str(e)
    else:got='accepted'
    ck('REJECT '+name,got,reason)


def xy(x=0,y=0):
    return np.tile(np.array([x,y],dtype=float),(30,1))


def row(j,k,f,speed,cg=True,nh=False):
    return m.Row(seed=j,scene=k,fold=f,speed=speed,cg=cg,nh=nh,
                 rg=10,rs=10,cg10=5,s10=5,pg=xy(1,0),ps=xy(1,0),
                 score=1.,pick=4,s_on=True,s=xy(0,1),alpha=1.,
                 n6=xy(),base=xy(),direct=xy(),W=xy(),D=xy(),T=xy(),u=xy())


def original(rows):
    return [(r.seed,r.scene,r.pick,np.float64(r.score).tobytes(),r.s_on,
             r.s.tobytes(),r.ps.tobytes(),r.fold) for r in rows]


def parameter_rows(j):
    a=replace(row(j,'a',0,2),pg=xy(5,10),ps=xy(1,2),s10=1,
              W=xy(-1,2),alpha=2.,D=xy(1,-2),T=xy(3,-2))
    y=7 if j==2 else 3
    ps=xy();ps[-1,1]=y
    pg=xy();pg[-1,1]=15
    b=replace(row(j,'b',3,1,False,True),pg=pg,ps=ps,n6=xy(1,1),
              cg10=15,s10=y,rs=20 if j==1 else 10)
    c=replace(row(j,'c',2,3,False,False),pg=xy(5,10),ps=xy(1,2),s10=1)
    e=replace(row(j,'d',1,9),ps=xy(1,1),pg=xy(1,1),rs=20)
    return a,b,c,e


rows=tuple(v for j in range(3) for v in parameter_rows(j))
orig=original(rows)
layout=m.prepare(rows)
by_key={b.key:b for b in layout.blocks}
ck('A scene order',layout.scenes,('a','b','c','d'))
ck('A partition',sorted(by_key),sorted((j,g,q) for j in range(3) for g,q in
                                       [('low','on'),('high','off'),('high','on')]))
common=('CG.x','CG.y','N6','B','V.direct')
donor=('W','alpha.D','alpha.T')
for j in range(3):
    lo=by_key[j,'low','on'];off=by_key[j,'high','off'];hi=by_key[j,'high','on']
    ck('A folds '+str(j),lo.folds,((0,10,10,5,1),(3,10,20 if j==1 else 10,15,7 if j==2 else 3)))
    ck('A state '+str(j),lo.gates,(('a',True,False),('b',False,True)))
    flags=((j!=1,j!=2,True),(j!=1,j!=2,False))
    ck('A tests '+str(j),lo.tests,flags)
    ck('A off '+str(j),off.b3.names,('pG.x','pG.y')+donor)
    ck('A high '+str(j),hi.b3.names,common+donor+('pS.x','pS.y'))
    keep=('pS.y',) if j==0 else ('pS.x','pS.y')
    expected=common+donor+keep
    ck('A columns '+str(j),lo.b3.names,expected)
    ck('A signs '+str(j),lo.b3.free,(True,)*3+(False,)*5+(True,)*len(keep))
    ck('A borrower '+str(j),tuple(tuple(z[:2]) for z in lo.b3.columns[5:8]),
       ((-1,2),(2,-4),(6,-4)))
    pg_y=np.zeros((2,30));pg_y[0,:]=2.;pg_y[1,-1]=7. if j==2 else 3.
    pg_x=np.zeros((2,30));pg_x[0,:]=1.
    refs={'x':pg_x,'y':pg_y}
    ck('A bytes '+str(j),lo.axis_bytes==tuple((key[-1],refs[key[-1]].tobytes()) for key in keep),True)
    # Fold 3 vanishes entirely, but choice and columns still belong to the original block.
    two,three,local=lo.draw((2,0,1,1))
    ck('A fold lost '+str(j),(local,three.names,three.keep,three.free),
       ((2,0),expected,lo.b3.keep,lo.b3.free))
    ck('A retained '+str(j),all(three.names.index(name) in three.keep for name in keep),True)
    for name in keep:
        i=three.names.index(name);a=int(name.endswith('y'))
        got=np.array(three.columns[i],dtype=float).reshape(2,30,2)
        ck('A scored '+str(j)+name,got[:,:,a].tobytes()==refs[name[-1]].tobytes()
           and np.count_nonzero(got[:,:,1-a])==0,True)
    actual=d.execute(three,True)
    ck('A consumed '+str(j),(actual.problem.names,actual.point,actual.proof.lower),(expected,0,0))
    ck('A consumed raw '+str(j),actual.problem.columns==lo.b3.columns,True)
    print('AXES',lo.key,lo.folds,lo.gates,lo.tests,three.names,'effective',tuple(three.names[i] for i in three.keep))
layout.unchanged(rows)
ck('A S originals',original(rows)==orig,True)
reject('A grid',lambda:m.prepare((replace(rows[0],cg10=4),)+rows[1:]),'grid')
reject('A winner',lambda:layout.unchanged((replace(rows[0],pick=3),)+rows[1:]),'S-changed')
last=rows[1].ps.copy();last[-1,1]=np.nextafter(3.,4.)
reject('A score bit',lambda:layout.unchanged((rows[0],replace(rows[1],ps=last))+rows[2:]),'S-changed')
reject('A positions',lambda:layout.unchanged((rows[1],rows[0])+rows[2:]),'S-changed')
# Hand reference. Every opponent can move along x only. u is vertical (5 and 2).
# V leaves lengths 3 and 1. Seed-wise averaging then scene averaging gives 3/2.
def hand(j):
    a=replace(row(j,'A',0,2),s=xy(0,2),u=xy(0,5))
    b=replace(row(j,'B',1,3,False,False),u=xy(0,2))
    return a,b


base=m.prepare(tuple(v for j in range(3) for v in hand(j)))
draws=((2,0),(0,2),(2,0))
point,results,totals=d.series(base,draws)
ck('B retained including repeated',len(results),3)
for step in (2,3):
    ck('B point '+str(step),point.difference(step),Q(3,2))
    ck('B sequence '+str(step),tuple(a.difference(step) for a in results),(2,1,2))
    ck('B on '+str(step),tuple(a.difference(step,'on') for a in results),(2,0,2))
    ck('B off '+str(step),tuple(a.difference(step,'off') for a in results),(0,1,0))
for draw in results:
    ck('B denominator',draw.denominator,6)
    ck('B empty: fixed point, no receipt',
       all(p.point_weights==q.point_weights and not p.missing and
           p.contribution(2)==p.contribution(3)==0 for p,q in zip(draw.parts,point.parts) if not p.mass),True)
ck('B counts',totals,dict(empty=9,inherited=0,missing_blocks=0,missing_steps=0,missing_draw=0,
                          over_draw=0,route2_draw=0,draws=3,min_eigen=1,max_weight=0))
reject('B invalid count',lambda:d.series(base,((1,2),)),'draw')
print('DRAW hand',totals)

# Exact witness receipts independent of iteration. No new solver runs on this fixture.
def packet(b):
    w=(Q(0),)*len(b.names)
    cert=plane.certify(b,w)
    return d.Evidence(b,cert.point_hi,w,cert,False,False)


c=(1,1)
packs=tuple((packet(f.b2),packet(f.b3)) for f in base.blocks)
fixed=tuple((x.weights,y.weights) for x,y in packs)
def reduce(q):
    return d.assemble(base,c,q,fixed)


def weaker(f,x,y):
    if f.key[-1]=='off':
        return x,y
    # A genuine but loose dual witness: w_CG.x=1 yields a full cap debit.
    p=plane.certify(f.b2,(1,0,0,0,0))
    return replace(x,proof=p),y


weak=tuple(weaker(f,x,y) for f,(x,y) in zip(base.blocks,packs))
better=reduce(weak)
ck('C loose valid',[(p.own,p.inherited,p.third) for p in better.parts if p.key[-1]=='on'],[(0,5,5)]*3)
ck('C stronger inherited',(better.counts['inherited'],better.counts['missing_draw'],better.difference(2)),(3,0,Q(3,2)))
def insufficient(second,third):
    return reduce(tuple((replace(x,proof=None) if second and f.key[-1]=='on' else x,
                         replace(y,proof=None) if third and f.key[-1]=='on' else y)
                        for f,(x,y) in zip(base.blocks,packs)))


lost2=insufficient(True,False)
lost3=insufficient(False,True)
lost=insufficient(True,True)
ck('C only second missing',(lost2.counts['inherited'],lost2.difference(2),lost2.difference(3)),(3,Q(3,2),Q(3,2)))
ck('C third missing',(lost3.counts['inherited'],lost3.difference(2),lost3.difference(3)),(0,Q(3,2),-1))
ck('C both missing subtract V',(lost.difference(2),lost.difference(3),lost.denominator),(-1,-1,6))
ck('C retained sequence',tuple(z.difference(2) for z in (better,lost2,lost3,lost)),(Q(3,2),Q(3,2),Q(3,2),-1))
t=d.summarize((better,lost2,lost3,lost))
ck('C separate counters',tuple(t[k] for k in ('draws','missing_steps','missing_blocks','missing_draw','inherited','over_draw','route2_draw')),
   (4,12,9,3,6,4,3))
print('DRAW evidence',t)
x,y=packs[0]
reject('C invented lower',lambda:reduce(((replace(x,proof=replace(x.proof,lower=Q(6))),y),)+packs[1:]),'certificate')
reject('C wrong multiplicity',lambda:reduce(((replace(x,problem=replace(x.problem,count=(2,)*30)),y),)+packs[1:]),'problem')
reject('C point substituted',lambda:reduce(((replace(x,point=Q(0)),y),)+packs[1:]),'point')
for p,h in targets:read(T/p,h)
print('RESULT: PASS')
