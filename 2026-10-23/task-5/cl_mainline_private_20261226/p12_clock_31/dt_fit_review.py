"""One local DenseTNT fit-path diagnosis. No production inputs, threads, workers, or site calls."""
from pathlib import Path
import hashlib
where=Path(__file__).resolve().parent
base=(where/'nd_gate_compare13.py').read_bytes()
assert hashlib.sha256(base).hexdigest()=='2c3c88b3d1b49ce554c782f24ed8e1f71df0df3818efd56461dd5ac69132cccf'
# Frozen numerical fixture constructor, pinned old fit module and single analytical function loader.
exec(base.decode().split('\nc=helpers(')[0])
dt=ROOT/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r/work/variant'
ov=ROOT/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p/train30p/w6/DT2/t5'
manifest=pinned(dt/'SOFTWARE.tsv','e359d91a6491a771987715943f253edc68b5ed003fb8068a581c2a4d552a1df1')
P={Path(s).name:(Path(s),h) for s,_,h in (r.split('\t') for r in manifest.decode().splitlines())}
def bits(name,folder,names,**env):
    p,h=P[name]
    return helpers((folder/name if folder==dt else folder/p),h,names,**env)
c=bits('chain_i.py',ov,['physical','TAGS','ALPHAS'])
blocks=bits('blocks_29g.py',ROOT,['GRID'])
check=bits('f029.py',dt,['check','NAMES'],packet=NS(c=c,TAGS=c.TAGS,ALPHAS=c.ALPHAS),link=NS(blocks=blocks)).check
bind=bits('entry_h.py',ov,['bind']).bind
import math
w=bits('worlds_i.py',ov,'noise SHAPE AXIS OTHER T signals sides nearest stream rounded CONFIG'.split(),math=math,sha256=hashlib.sha256)
fresh=types.ModuleType('fresh')
exec(compile(pinned(dt/'fit_n_r3.py',P['fit_n_r3.py'][1]),'dtfit','exec'),fresh.__dict__)
def compare(t,j,a,cell,bank):
    reason='pass'
    try:
        p=old.packet(t,a,j,'DenseTNT')
        expected,arms=p.choices,p.arms
    except ValueError as err:
        reason=str(err)
        if reason!='winner-or-gate-mismatch': raise
        frame=err.__traceback__
        while frame.tb_frame.f_code is not old.packet.__code__:frame=frame.tb_next
        d=frame.tb_frame.f_locals
        expected,arms=d['choices'],d['arms']
        i=d['i']; s=arms['S']; z=expected['S']
        assert d['k']==s.j[i] and bool(d['values'][d['k']]>z['tau'])!=bool(s.act[i])
        print('old failure synthetic sample',j,a,i,'same winner',int(d['k']),'original/physical/tau',s.original_score[i],d['values'][d['k']],z['tau'])
    p=fresh.packet(t,a,j,'DenseTNT')
    check(cell,bank,p,j,a)
    assert repr(expected)==repr(p.choices)
    for k,arm in arms.items():
        for member in ('move_mm','act')+(('j','executed_position') if k in ('S','Sdonor') else ()):
            assert getattr(arm,member).tobytes()==getattr(p.arms[k],member).tobytes()
    assert arms['S'].original_score.tobytes()==p.arms['S'].original_score.tobytes()
    return reason,p
v=test(2,101)
cell=NS(name='DenseTNT',keys=v.d.window_id,records=(v.rows,),live=tuple(range(101)))
out,probe=compare(v,0,1,cell,[(None,None,y) for y in v.target])
print('reused witness old observed',out,'expected winner-or-gate-mismatch, new consumer passed',bool(not probe.arms['S'].act[19]),'expected True')
assert out=='winner-or-gate-mismatch' and not probe.arms['S'].act[19]
# Independent DT-shaped example using production AB noise, A and B signals and original rounding,
# with 29 inputs, shared history, synthetic anchor identifiers, variable menus and fold assignment.
n=101
records=[test(j,n).rows for j in (2,3,4)]
keys=v.d.window_id
for rows in records:
    for i,r in enumerate(rows):
        r.x[:21]=records[0][i].x[:21]
        r.fold=int(hashlib.sha256(('womd-fold-v1|'+keys[i]).encode()).hexdigest(),16)%5
        if i%4==0:r.delta=r.delta[:0]
        r.positions=tuple(range(32,32+len(r.delta)))
        r.actions=tuple(range(len(r.delta)))
live=tuple(i for i,r in enumerate(records[0]) if r.positions)
cell=NS(name='DenseTNT',keys=keys,records=records,live=live)
X=np.stack([r.x for r in records[0]])
s0=np.stack([r.native/1000. for r in records[0]])
menus=[(r.delta+r.native)/1000. for r in records[0]]
cfg,ax,metres,size,push=w.CONFIG
e=np.stack([w.noise(cfg,k,metres,ax) for k in keys])
A,B,_=w.signals(cfg,ax,size/1000.,push,X,X[:,20],s0,menus)
y=w.rounded(s0+e+A+B)*1000.
y.setflags(write=False)
bank=[(k,k,v) for k,v in zip(keys,y)]
stats=collections.Counter()
links=[];allrows=[]
for j,rows in enumerate(records):
    t=fresh.calibrate(rows,y,keys,np.array(live))
    byrow={}
    for a in range(5):
        reason,p=compare(t,j,a,cell,bank)
        stats[reason]+=1
        s=p.arms['S']
        for i in p.test_idx:
            r=rows[i]
            byrow[i]=(NS(seed=j,scene=keys[i],fold=a,u=p.u_mm[i],pick=int(s.j[i]),ps=s.prior_mm[i],score=float(s.score[i]),
                         s=s.move_mm[i],s_on=bool(s.act[i]),speed=int(p.speed[i])),
                      NS(key=keys[i],fold=a,anchor=keys[i],target=bank[i][2],cal=p.cal_mm[i],u=p.u_mm[i],actions=r.actions,delta=r.delta))
    links.append(tuple(byrow[i][1] for i in live))
    allrows.extend(byrow[i][0] for i in live)
bind(cell,bank,allrows,links)
print('one synthetic AB world, old outcomes (descriptive)',dict(stats))
print('new packets observed',sum(stats.values()),'expected 15, geometry/execution checks',len(allrows),'expected',3*len(live))
assert sum(stats.values())==15 and len(allrows)==3*len(live)
print('PASS. One deterministic synthetic case plus one AB teacher/consumer case. No student, full job, production data, or attribution of site error.')
