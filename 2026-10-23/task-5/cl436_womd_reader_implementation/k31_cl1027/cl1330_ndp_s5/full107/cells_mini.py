"""Delta check for the added pre-selection observations, with a separate draw."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mini import M,B,Fixture,ordered,dbs,Series,one
s=Series(M,B,ordered,dbs,eps=1e-6)
for g in [(3,'P0',0,0),(3,'P2',3,0)]:
    f=Fixture(g)
    a=one(M,B,f,f.cfg,ordered,dbs,s.plants,g,s.base,s.evidence,1e-6)
    assert a['views']==6
    print('synthetic grid',g,'S',25*200*6,'N6 fields',25*25*6,flush=True)
