"""Synthetic projection tests only. No real reader, draws, statistics or source artifacts."""
from pathlib import Path
from types import SimpleNamespace as Obj
from copy import deepcopy
import sys
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root),str(root.parent/'aux_np_28j_occupancy'),
              str(root.parents[2]/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'/'aux_dt_28j')]
from ndp_keys import translation_cells,n2_cells

checks=0
def test(label, expected, got):
    global checks
    checks+=1
    print(checks,label,'expected',expected,'observed',got,flush=True)
    if got!=expected:
        raise AssertionError(label)

def bad(label,why,fn,*args,**kwargs):
    try:
        fn(*args,**kwargs)
    except ValueError as e:
        test(label,why,str(e))
    else:
        test(label,why,'accepted')

# Producer, T1 and scenario namespaces intentionally differ. Original positions have gaps.
seed=20261007
source=('toy',)
base=Obj(model='NDPNet',source=source,seed=str(seed),
         windows=(Obj(pos=2,name='final-A',slots=tuple(range(70,39,-1)),outside=(100,)),
                  Obj(pos=5,name='final-B',slots=(38,),outside=())))
roster=[91]+list(range(70,39,-1))
windows=[dict(window_id='u',scenario_id='z',roster=[91,38],outside=[]),
         dict(window_id='excluded',scenario_id='x',roster=[91],outside=[]),
         dict(window_id='v',scenario_id='y',roster=roster,outside=[100])]
links=[(2,'final-A','v','y'),(5,'final-B','u','z')]

def prod(m,i,amp,ref):
    p=Obj(method=m,index=i,members=(ref,),seal='synthetic',model='NDPNet',seed=str(seed),source=source)
    meta=dict(product=m,amplitude=amp,stream_amplitude=amp,seed=seed,predictor='model',model='ndpnet')
    if m=='N2':
        meta['excluded_actions']='O'
    return p,meta

a,ma=prod('N1','0',0.1,'first')
b,mb=prod('N1b','0',0.1,'second')
c,mc=prod('N1b','2',1.0,'curve')
na=[('v','N1:%d:0'%i,i+10) for i in range(31,0,-1)]
nb=[('v','N1b:%d'%i,i+50) for i in range(30,-1,-1)]
packets=[(a,ma,na),(b,mb,nb)]

def translation(rows=windows,ids=links,items=packets,unit='mm'):
    return translation_cells(base,rows,ids,'toy','T3',(a,b),items,unit=unit)

ta,tb=translation()
test('T1 order',[(2,'final-A'),(5,'final-B')],[(i,w) for i,w,_ in ta.rows])
test('N1 physical first',(('first','final-A',('N1',70,0),(70,)),11),ta.rows[0][2][0])
test('N1 physical last',(('first','final-A',('N1',40,0),(40,)),41),ta.rows[0][2][-1])
test('N1b flat',(('second','final-A',('N1b',30),tuple(range(70,39,-1))),80),tb.rows[0][2][-1])
test('empty',(),tb.rows[1][2])
tc,=translation_cells(base,windows,links,'toy4','T4',(c,),[(c,mc,nb)],unit='mm')
test('curve subset',('curve','final-A',('N1b',0),tuple(range(70,39,-1))),tc.rows[0][2][0][0])
bad('wrong stage','scope',translation_cells,base,windows,links,'toy4','T4',(a,),[(a,ma,na)],unit='mm')
bad('wrong unit','unit',translation,unit='m')
bad('window count','support',translation,ids=links[:-1])
bad('repeat window','duplicate window',translation,rows=windows+[windows[0]])
bad('roster','physical order',translation,rows=windows[:2]+[dict(windows[2],roster=[91,69,70]+roster[3:])])
for j,v,why in [(0,0,'T1 order'),(1,'z','T1 order'),(2,'absent','window'),(3,'x','scenario')]:
    update=list(links[0]);update[j]=v
    bad('binding '+str(j),why,translation,ids=[tuple(update),links[1]])
for fld,v,why in [('seed',20261008,'seed'),('model','foreign','model'),('amplitude',0.3,'amplitude')]:
    bad(fld,why,translation,items=[(a,dict(ma,**{fld:v}),na),packets[1]])
for name,why,cells in [('duplicate','duplicate key',na+[na[0]]),('missing','draw coverage',na[1:]),
                       ('slot','draw coverage',[('v','N1:0:0',41)]+na[1:]),
                       ('nonfinal','nonfinal',[('excluded','N1:31:0',41)]+na[1:]),
                       ('value','ADE_mm',[('v','N1:31:0',-1)]+na[1:])]:
    bad(name,why,translation,items=[(a,ma,cells),packets[1]])

# Independent artificial N2 packs. Ledger gains, winners and draw matrices are never computed.
d,md=prod('N2','0',0.01,'low')
e,me=prod('N2','1',0.1,'high')
both=((d,md),(e,me))
acts={}
entries={}
tokens={}
for wid,name,ids,out in [('v','final-A',roster,[100]),('u','final-B',[91,38],[])]:
    raw=[('S0',ids,None,None)]
    rec=[(0,-1,'','',-1,7,None)]
    physical=[('S0',)]
    for i,x in enumerate(ids[1:],1):
        left=[v for v in ids if v!=x]
        raw.append(('D:'+str(i),left,x,None))
        rec.append((1,i,str(x),'',-1,8,None))
        physical.append(('D',x))
    if out:
        for i,x in enumerate(ids[1:],1):
            left=[v for v in ids if v!=x]
            raw.append(('R:%d:0'%i,left+[100],x,100))
            rec.append((2,i,str(x),'100',0,9,None))
            physical.append(('R',x,100))
    for i,x in enumerate(ids[1:],1):
        raw.append(('O:'+str(i),[v for v in ids if v!=x]+[x],x,x))
    acts[wid]=raw
    entries[name]=rec
    moved=tuple(ids[1:]+out)
    tokens[name]=tuple((p,tuple((p.members[0],name,key,moved) for key in physical)) for p,_ in both)
route=Obj(seed=str(seed),main=Obj(source=source),access='toy',full=tuple(
    (w.pos,w.name,(None,None)+tokens[w.name]) for w in base.windows))
n2={(seed,i):dict(ledger=dict(label=str(seed)+'/eps'+str(i),actions=deepcopy(entries)),
                  rows=[dict(scenario_id=w.name,J0_t=7) for w in base.windows]) for i in range(2)}
def run2(items=both,data=n2,raw=acts):
    return n2_cells(base,windows,links,route,items,raw,data,unit='mm')
cells,pairs=run2()
test('eps order',['low','high'],[c.rows[0][2][0][0][0] for c in cells])
test('swap retained',(('R',40,100),9),(cells[1].rows[0][2][-1][0][2],cells[1].rows[0][2][-1][1]))
test('native and delete',(('S0',),('D',38)),tuple(v[0][2] for v in cells[0].rows[1][2]))
test('same pairing',True,pairs[1][1][0] is n2[(seed,1)]['rows'][0])
bad('reversed eps','N2 order',run2,items=both[::-1])
changed=deepcopy(n2)
changed[(seed,1)]['ledger']['label']=str(seed)+'/eps0'
bad('target label','target',run2,data=changed)
bad('formal missing','actions',run2,raw=dict(acts,u=acts['u'][:-1]))
for j,v in [(1,2),(2,'39'),(3,'other'),(4,1)]:
    changed=deepcopy(n2)
    block=changed[(seed,0)]['ledger']['actions']['final-A']
    rec=list(block[-1]);rec[j]=v;block[-1]=tuple(rec)
    bad('replacement field '+str(j),'N2 identity',run2,data=changed)
changed=deepcopy(n2)
changed[(seed,1)]['ledger']['actions']['final-B'].pop()
bad('delete missing','action coverage',run2,data=changed)
changed=deepcopy(n2)
changed[(seed,1)]['rows'].reverse()
bad('pair order','paired_order',run2,data=changed)
print('FINISHED new projection observations',checks)
