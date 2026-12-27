"""No ssh, no issuance, no disk writes. Substitute synthetic receipts for all future stages."""
import sys,io,json,hashlib,time
from pathlib import Path
from unittest.mock import patch
w=Path(__file__).resolve().parent
s=(w/'follow.py').read_text()
data={}
def sha(b):return hashlib.sha256(b).hexdigest()
real=Path.open
class Mem(io.BytesIO):
 def __init__(self,p):self.p=p;super().__init__()
 def close(self):
  if not self.closed:data[self.p.name]=self.getvalue()
  super().close()
def op(p,mode='r',*a,**kw):
 if 'x' in mode:
  assert p.parent==w and p.name not in data
  return Mem(p)
 assert mode in ('r','rb')
 if p.name=='stdout.txt' and p.parent.name.startswith('999999_'):return io.BytesIO(raw) if mode=='rb' else io.StringIO(raw.decode())
 if p.name in data:return io.BytesIO(data[p.name])
 return real(p,mode,*a,**kw)
prev='p06'
grant=sha((w/'grant06.json').read_bytes())
for tag in ('c06','p07','c07','p08','c08'):
 z=dict(state='CLOSED',stage=prev,parent_exit=0,rows=36854,codes=[0,0] if prev[0]=='p' else [0],grant=grant,closed=sha(('fixture'+tag).encode()))
 raw=('local\n'+json.dumps(z)+'\nadmit '+str(time.time())+' room_after_8 9999\nGPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 610.57.04, 32133 MiB, 0 %\n0\n').encode()
 with patch.object(Path,'open',op),patch.object(sys,'argv',['fixture',tag,'999999',sha(raw)]),patch('builtins.print',lambda *a:None):
  exec(compile(s,'fixture','exec'),dict(__file__=str(w/'follow.py')))
 grant=sha(data[tag+'.grant.json'])
 assert grant.encode() in data['issue_'+tag+'.sh'] and grant.encode() in data['stage_'+tag+'.sh']
 assert (tag+'.receipt').encode() in data['issue_'+tag+'.sh']
 prev=tag
 print('in-memory synthetic preparation and receipt binding',tag,'OK')
