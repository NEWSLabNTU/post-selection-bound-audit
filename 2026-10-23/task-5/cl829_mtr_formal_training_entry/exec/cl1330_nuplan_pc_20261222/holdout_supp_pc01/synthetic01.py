"""Only fabricated array interface. No inputs, permits, or data files."""
from pathlib import Path
import sys,hashlib
import numpy as np
d=Path(__file__).resolve().parent
b=Path('cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01').resolve()
for p,h in ((d/'scalars07b.py','492591028529ad176ee537489beaee316e3cec062215f94fe11149b15da18378'),
            (b/'wfledger/scoring.py','e0ebe722bf1861dc9e1d5b383eb99248f703571f7384df78f393dabba40b84ac')):
    got=hashlib.sha256(p.read_bytes()).hexdigest()
    print('expected',h,'observed',got)
    assert got==h
sys.path[:0]=[str(d),str(b)]
from scalars07b import window,ARMS,donor_totals
from wfledger.scoring import loss_row
from wfledger.ledger import Prediction
t=np.zeros((2,64,30,2),np.float32);t[:,:,:,0]=4
t[0,0,:,0]=2;t[0,1,:,0]=1;t[1,0,:,0]=3;t[1,2,:,0]=1
p=np.zeros((2,64),np.float32);p[0,:2]=.5;p[1,2]=1
pred=Prediction((t,p,p.argmax(axis=1)))
pred.kept=np.array([[1,2,3,4,5,6],[2,1,3,4,5,6]])
y=np.zeros((30,2));corr=y.copy();corr[:,0]=.25
arms={}
for name in ARMS:
    row=int(name=='S')
    step=y if name in ('C-med','S') else corr
    arms[name]=(row,step,t[row,pred[2][row]]-corr-step)
fields=np.broadcast_to(t[0,0],(20,30,2))
w=window('synthetic',[{'kind':'S0'},{'kind':'R'}],pred,y,corr,arms,fields,loss_row)
a,r=(x['losses'] for x in w['actions'])
for k,x,z in [('S0 top,min6,weighted',(a['top1_ade_mm'],a['minade_mm'],a['weighted_ade_mm']),(2000.,1000.,1500.)),
              ('R calibrated and Ea0',(r['cal_R_top1_mm'],r['native_winner_ade_mm']),(750.,3000.)),
              ('sse',w['S0_top1_sse_m2'],120.),
              ('arm FDE',[w['arms'][k]['fde_3s_mm'] for k in ARMS],[1750.,1500.,1500.,750.,1500.,1500.]),
              ('H and H_nat',[w['donor_mm'][k] for k in ('H','H_nat')],[(1000.,1000.),(1000.,1000.)]),
              ('H_fde and q0 outside',(w['H_fde_mm'],w['q0_outside_six']),(1000.,True))]:
    print(k,'expected',z,'observed',x)
    assert x==z
print('synthetic one recording',donor_totals([w],'H_nat'))
print('No live data, persistence, draw generation, policy fit, access or bands.')
