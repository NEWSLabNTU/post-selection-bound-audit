"""Only new P1 endpoints and schedule handoff. No 107-group computation."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mini import M,B,Fixture,ordered,dbs,Series,one
s=Series(M,B,ordered,dbs,eps=1e-6)
for g in [(1,'P0',0,0),(1,'P1',1,0)]:
    f=Fixture(g)
    label,result=s.next(f,f.cfg)
    assert label==g and result['matched_joint']
    print('calibration stream prefix',label,'views',result['views'],flush=True)
for g in [(1,'P1',2,0),(1,'P1',4,0),(1,'P1',2,1)]:
    f=Fixture(g)
    result=one(M,B,f,f.cfg,ordered,dbs,s.plants,g,s.base,s.evidence,1e-6)
    assert all(result['cells'][k][v].W0==s.results[s.plan[0]]['cells'][k][v].U
               for k in result['cells'] for v in ('W4','W2'))
    print('P1 same-background',g,result['views'],len(result['cells'])*2,flush=True)
