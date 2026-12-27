"""Only generated metadata, impossible names, no ledger I/O."""
import sys, json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
D = Path(__file__).resolve().parent
sys.path.insert(0,str(D.parents[1]))
from wf_k31_day_mt.r2 import adapter as a, inpass
A = D.parents[5]/'cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/ref22'
sys.path.insert(0,str(D.parents[2]/'apply'))
for k,h in [('actions','84136294ab095864d96de0a991f2441b88b3b287e4b2051a6e1ef894cafecad2'),
            ('handoff','cee9800ec3db3eb9150eeaf6702beef02864cfd2bdf4e9c2c10f38f0f7bd2e66')]:
    if a.digest(((A if k=='actions' else D.parents[2]/'apply')/(k+'.py')).read_bytes()) != h:
        raise ValueError('apply source mismatch')
sys.path.insert(0,str(A))
import actions
if not __debug__:
    raise RuntimeError('assertions required')
levels=[0,1,19,20,26,27,44,45,52,53]
m,w=[],[]
for i,L in enumerate(levels):
    rec='edge%d'%i
    slots=['ego'] + list(range(1,32))
    rows=[dict(kind='S0',slot=-1,candidate=-1)]
    rows.extend(dict(kind='D',slot=o,candidate=-1) for o in slots[1:])
    rows.extend(dict(kind='R',slot=o,candidate=c) for o in slots[1:] for c in range(L))
    m.append(dict(key=json.dumps([rec,i,'ego']),recording=rec,day=rec,excess=L,
                  city='boston',vehicle=rec,date=rec))
    w.append(dict(key=dict(recording_id=rec,anchor_us=i,center_id='ego'),actions=rows,
                  vehicle_day=rec,slot_ids=slots,candidate_ids=list(range(L)),window_id=rec))
hits=np.array(levels)>0
batch=SimpleNamespace(keys=[r['key'] for r in m],recording=[r['recording'] for r in m])
scores=np.arange(len(levels),dtype=float)
matched=actions.matching(batch,scores,hits,hits)
private=dict(N6=dict(acted=hits),S=dict(acted=hits,ungated_row=[-1]+[32]*(len(levels)-1)),
             W_S=matched,W_N6=matched,cells=actions.quintiles(scores,np.array(levels)),
             A_S=dict(acted=hits,menus=[list(range(32,len(r['actions']))) for r in w]))
member=a.member(m,w,private,{})
def reject():
    try:a.member(m,w,private,{})
    except a.day.IntegrityError:return
    raise AssertionError('inconsistent menu accepted')
L=np.array(levels)
correct=private['cells']['L_band'].copy()
assert list(correct)==[-1,0,0,1,1,1,1,2,2,2]
old=np.where(L>0,np.searchsorted([26,52],L),-1)
private['cells']['L_band']=old
reject()
for i in np.flatnonzero(old!=correct):
    private['cells']['L_band']=correct.copy()
    private['cells']['L_band'][i]=old[i]
    reject()
print('SYNTHETIC_ONLY',levels,'accepted',correct.tolist(),'rejected',old.tolist(),'individual',L[old!=correct].tolist())

