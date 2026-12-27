"""PC-only synthetic transition tests for the new pre-START branch."""
import sys,types,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
sys.modules['resource']=types.ModuleType('resource')
from unittest.mock import patch
import concurrent139 as c
class Proc:
    def __init__(self,p):self.p=p
    def __truediv__(self,k):return self
    def stat(self):return types.SimpleNamespace(st_uid=1000090)
    def exists(self):return mode!='missing'
    def read_bytes(self):
        if self.p.endswith('4021607'):
            state,tick,pp='S',1141562446,1
        else:
            state,tick,pp=('Z' if mode=='zombie' else 'S'),1142361740,4021607
        return f"(name) {state} {pp} ".encode()+b'0 '*17+str(tick).encode()
with patch.object(c,'Path',Proc),patch.object(c,'read',lambda p:b'4021607'),patch.object(c.live,'boot',lambda:c.live.BOOT),patch.object(c,'transition',lambda:None),patch.object(c.live,'active',side_effect=FileNotFoundError):
    for mode in ['missing','zombie']:assert c.state()=='transition'
    mode='running'
    try:c.state()
    except ValueError:pass
    else:raise AssertionError()
for i,(end,total) in enumerate(c.LIMITS):
    assert c.bound(end-1,total-1)==total
    if i<7:assert c.bound(end,total)==c.LIMITS[i+1][1]
assert c.bound(5858,3150786)==3150786
print('PASS transition absent, zombie, conflict, all 8 segment bounds')
