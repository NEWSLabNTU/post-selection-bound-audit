
# ======================================================================================
# h_run_v1 additions. Everything above this line is a byte-identical copy of
# /root/autodl-tmp/data_size_learning_curve_v1/data.py (SHA256 in vendor_copies/COPY_SHA256.json).
# Only two operations are added below: translation (shift) and deletion. Input assembly stays
# mapping(): agents = [ego; pool[selected ranks]]; forwards stay modes_batch(); J stays gains_J()/metrics().
# ======================================================================================
def h_valid_frames(agent):
 # Same rule as cross_backbone/legacy_core.py:68-70 valid_rows(). A missing frame is the all-ones row
 # left by Wayformer/utils.py torch.ones((num_agents,T,9)); its class one-hot (columns 5:8) sums to 3.
 import numpy as np
 t=agent[:,5:8];return np.all((t==0)|(t==1),axis=1)&(t.sum(axis=1)==1)
def h_shift(a,rank,delta,theta):
 """Arrays dict with pool[rank] translated by delta*(cos theta, sin theta) on its valid history frames
 only (columns 0,1; ego frame; metres). Other columns, other agents, ego, map and ranks are untouched."""
 import numpy as np
 assert a['pool'].dtype==np.float32 and 0<=rank<len(a['pool'])
 pool=a['pool'].copy();v=h_valid_frames(pool[rank])
 pool[rank,v,0]=(pool[rank,v,0].astype(np.float64)+float(delta)*np.cos(float(theta))).astype(np.float32)
 pool[rank,v,1]=(pool[rank,v,1].astype(np.float64)+float(delta)*np.sin(float(theta))).astype(np.float32)
 b=dict(a);b['pool']=pool;return b
def h_delete(ranks,o):
 """Rank set minus o with order kept; mapping() then assembles K-1 agent rows, no refill."""
 r=tuple(x for x in ranks if x!=o);assert len(r)==len(ranks)-1;return r
