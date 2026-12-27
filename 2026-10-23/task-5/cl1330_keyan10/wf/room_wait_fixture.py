import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from station_adm02 import *
def sample(n,g):
    now=time.time_ns()
    return ('WF241 ADMIT wf20261006_a01 %d %d 0 %d %d %d UNUSED\n'%(now,n+94*2**30,n,16*2**30,g)).encode()
for n,g,expected in ((13897350640,28680,'wait_only'),(16*2**30,7448,'wait_only'),(16*2**30,7449,'eligible_snapshot')):
    need(readiness(20261006,sample(n,g))==expected)
try:readiness(20261007,sample(16*2**30,7449))
except ValueError:pass
else:raise ValueError('attempt conflict')
print('Synthetic snapshot only. Low RAM and low VRAM confer no launch permission, exact boundary recognized, other seed rejected. No ticket.')
