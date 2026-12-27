"""PC-only hand-computable §2 controls, no real records or cached outputs."""
import sys,json,hashlib
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
sys.path.insert(0,str(here.parents[4]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330'))
from cal2 import Cal2, SEEDS, IdentityError
from wf_k31_day_mt.cosine22 import bands

# Two days. First recording has two windows, second recording one, last one.
# Day 1: M=-2 and X=-4 (on), H=6 (off), then M=3 X=0 (on). Day 2: L=0.
# All-window weights 1/8,1/8,1/4,1/2.
def case(fault=''):
    packages={}
    doc=dict(schema='wf31-day-v2',systems={})
    meta=[]
    windows=[]
    rows=[]
    for i,(rec,day) in enumerate(zip(('a','a','b','c'),('v','v','v','w'))):
        key=json.dumps([rec,i,0])
        L=int(i!=3)
        on=i in (0,2)
        j=62 if on else -1
        k=dict(key=key,city='boston',recording=rec,vehicle=day,date='date')
        meta.append(dict(k,day=day,excess=L))
        actions=[dict(kind='S0',slot=-1,candidate=-1)]
        if L:
            actions.extend(dict(kind='D',slot=o,candidate=-1) for o in range(1,32))
            actions.extend(dict(kind='R',slot=o,candidate=0) for o in range(1,32))
        slots=list(range(32)) if L else [0]+[None]*31
        windows.append(dict(window_id=str(i),key=dict(recording_id=rec,anchor_us=i,center_id=0),
            vehicle_day=day,actions=actions,candidate_ids=[44]*L,slot_ids=slots))
        rows.append(dict(k,vehicle_day=day,L=L,window_id=str(i),s_acted=on,
            arms={'S':'b:62' if on else 'C-med'},s_menu=['b:%d'%t for t in range(32,63)] if on else []))
    for s in SEEDS:
        acts=[True,False,True,False]
        a=dict(window_id=list('0123'),C_med=np.zeros((4,30,2)),
            S=dict(acted=acts,ungated_row=[62,32,62,-1],output=np.zeros((4,30,2))),
            A_S=dict(acted=acts,menus=[list(range(32,63)) if b else [] for b in acts]))
        d=dict(acted=acts,rows=[62,-1,62,-1],s_output=a['S']['output'])
        if fault=='wrong_physical' and s==SEEDS[0]:d['rows'][0]=61
        packages[s]=dict(system=s,ledger_sha=str(s),metadata=dict(rows=meta),windows=windows,private=a,displacement=d)
        doc['systems'][str(s)]=dict(ledger=str(s),windows=rows)
    blob=json.dumps(doc).encode()
    o=Cal2(packages,blob,hashlib.sha256(blob).hexdigest())
    reg=dict(coverage=dict(bits_checked=120),bands=dict(tables={'S-C-med':{}}))
    ref=reg['bands']['tables']['S-C-med']
    for seed in (*SEEDS,'average'):
        ref[str(seed)]=dict(status='defined',point=-.5 if not (seed==SEEDS[0] and fault=='anchor') else -.51)
    for s in SEEDS:
        for i,meta_row in enumerate(meta):
            arms=np.full((6,4),10.)
            if i==0:arms[3,0]=14.
            rc=np.full(31 if i<3 else 0,12.)
            if i==0:rc[-1]=14.
            if i==1 and fault!='zero':rc[0]=4.
            if i==2:
                rc[-1]=10.
                if fault!='zero':rc[0]=7.
            why=None
            if s==SEEDS[0]:
                if fault=='missing_unselected' and i==1:rc[1]=np.nan
                if fault=='bad_selected' and i==0:rc[-1]=13.
                if fault=='invalid' and i==3:why='mask'
            o.take(s,i,meta_row['key'],np.zeros((len(windows[i]['actions']),3)),rc,0.,arms,why)
    result=o.stage(reg,bands)
    for a in result.H_C.values():assert not a.flags.writeable
    return result.finish(bands.bind({},result.series))

r=case()
for s in (*SEEDS,'average'):
    assert r['points'][s]==dict(H_C=1.5,on_H_C=.75,off_H_C=.75,AM=.5,W1=-.5,W1_over_H_C=-1/3)
    assert r['decomposition'][s]==dict(missed=.75,forced_loss=.25,choice_gap=1.,total=2.)
    assert not r['issues'][s] and r['support'][s]['AM']==dict(windows=4,recordings=3,days=2)
r=case('zero')
assert r['issues']['average']['W1_over_H_C']=='zero_denominator'
assert r['points']['average']['AM']==-.25 and r['decomposition']['average']['total']==.5
for k in ['missing_unselected','anchor','bad_selected','invalid']:
    r=case(k)
    assert r['decomposition']['average'] is None and r['decomposition'][SEEDS[-1]]['total']==2.
    a=r['points'][SEEDS[0]]
    if k=='missing_unselected':assert a['W1']==-.5 and a['H_C'] is None
    if k in ('bad_selected','anchor'):assert a['W1'] is None and a['H_C']==1.5
    if k=='invalid':assert a['H_C'] is a['W1'] is None
try:case('wrong_physical')
except IdentityError:pass
else:raise AssertionError('misbound S physical row')
print('PASS synthetic hand sums: unequal recording/day weights, negative M and ratio, open zero gain, closed nonempty prewinner, empty, zero denominator with signed AM, selected and unselected defects, registered W1 mismatch, invalid window, physical row rejection, independent systems preserved')
