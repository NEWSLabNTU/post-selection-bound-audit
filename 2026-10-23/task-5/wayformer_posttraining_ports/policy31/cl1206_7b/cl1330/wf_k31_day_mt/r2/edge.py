"""Only generated metadata, impossible names, no ledger I/O."""
import sys, json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
D = Path(__file__).resolve().parent
sys.path.insert(0,str(D.parents[1]))
from wf_k31_day_mt.r2 import adapter as a, inpass
A = D.parents[2]/'apply'
for k,h in [('actions','6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68'),
            ('handoff','cee9800ec3db3eb9150eeaf6702beef02864cfd2bdf4e9c2c10f38f0f7bd2e66')]:
    if a.digest((A/(k+'.py')).read_bytes()) != h:
        raise ValueError('apply source mismatch')
sys.path.insert(0,str(A))
import actions
if not __debug__:
    raise RuntimeError('assertions required')
levels=[0,1,19,20,44,45]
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
scores=np.arange(6,dtype=float)
scores[2]=np.nan
matched=actions.matching(batch,scores,hits,hits)
private=dict(N6=dict(acted=hits),S=dict(acted=hits,ungated_row=[-1]+[32]*5),
             W_S=matched,W_N6=matched,cells=actions.quintiles(scores,np.array(levels)),
             A_S=dict(acted=hits,menus=[list(range(32,len(r['actions']))) for r in w]))
member=a.member(m,w,private,{})
assert [r['L_band'] for r in member['windows']]==[-1,0,0,1,1,2]
assert [len(r['s_menu']) for r in member['windows']]==[31*l for l in levels]
assert set(member['unavailable'])=={'W-N6-system','W-N6-recording','W-S-system','W-S-recording'}
assert a.pa.daily(member,{},'S-W-S-system') is None
assert all(a.pa.daily(member,{},key) is None for key in a.pa.THETA)
assert matched['system']['selected'] is None and matched['recordings']['edge2']['selected'] is None
assert not member['windows'][0]['s_acted'] and member['windows'][0]['arms']['S']=='C-med'
assert all(np.isnan(v) for v in inpass.loss_map(member['windows'][1],1,private,w[1],None,None,False).values())
def reject():
    try:a.member(m,w,private,{})
    except a.day.IntegrityError:return
    raise AssertionError('inconsistent menu accepted')
private['cells']['L_band'][2]=1
reject()
private['cells']['L_band'][2]=0
private['A_S']['menus'][2].reverse()
reject()
private['A_S']['menus'][2].reverse()
w[2]['actions'][32:34]=w[2]['actions'][33:31:-1]
reject()
print('SYNTHETIC_ONLY PASS L=0,1,19,20,44,45 bands=-1,0,0,1,1,2 full31L=preserved',
      'full31_L0=abstain shortfalls=4 missing_theta=4 invalid_mask=retained',
      'refused=wrong_band,reversed_menu,swapped_actions')
