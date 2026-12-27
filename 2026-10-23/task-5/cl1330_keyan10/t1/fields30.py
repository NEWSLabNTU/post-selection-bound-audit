from pathlib import Path
import sys, hashlib,json
R=Path('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense')
M=json.loads((R/'FILES.json').read_bytes())
for f in ('tables29','executed29','tables21','gain20'):
 p=R/'tree'/(f+'.py')
 assert hashlib.sha256(p.read_bytes()).hexdigest()==M[p.name]
sys.path.insert(0,str((R/'tree').resolve()))
import tables29 as t
def sample(x,y,actions,have):
 rows=[]
 for a,h in zip(actions,have):
  rows.append({'F0-29':{'S_abstain':not a,'S_action':('R',1) if a else None},'actions':[('R',1)] if h else []})
 m=[t.window(r) for r in rows]
 d=[u-v for u,v in zip(x,y)]
 out=t.e.one(x,y,d,*[[v[i] for v in m] for i in range(2)],[1/len(x)]*len(x),1e-9,empty=[r[2] for r in m],second={'W1':x,'W4':y,'W2':d})
 assert out['D_A']+out['off_direct']==sum(d)/len(d) and abs(out['W2_direct']-out['D_A'])<=out['T_off']
 print(out)
 return out
z=sample([-4,0,0,0],[2,-2,0,2],[1,0,0,1],[1,1,0,1])
assert z['D_A']==-2 and z['T_off']==.5 and z['acted']==2 and z['empty']==1
z=sample([0,0],[2,-4],[0,0],[1,1])
assert z['D_A']==0 and z['T_off']==3 and z['acted']==z['empty']==0
assert t.window({'F0-29':{'S_action':None}}) is None
try:t.window({'F0-29':{'S_action':('R',2),'S_abstain':False},'actions':[('R',1)]})
except t.e.Mismatch:pass
else:raise AssertionError()
print('PASS negative, zero gain action, nonempty off, all abstain, absent flag, illegal action')
