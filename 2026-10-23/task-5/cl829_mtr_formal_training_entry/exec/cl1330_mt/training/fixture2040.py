"""No ssh, no issuance, no disk writes. Substitute synthetic receipts for all future stages."""
import sys,io,json,hashlib,time
from pathlib import Path
from unittest.mock import patch
w=Path(__file__).resolve().parent
s=(w/'follow2040.py').read_text()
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
 if p.name=='stdout.txt' and p.parent.name.startswith('999998_'):return io.BytesIO(old) if mode=='rb' else io.StringIO(old.decode())
 if p.name=='stdout.txt' and p.parent.name.startswith('999999_'):return io.BytesIO(raw) if mode=='rb' else io.StringIO(raw.decode())
 if p.name in data:return io.BytesIO(data[p.name])
 return real(p,mode,*a,**kw)
prev='c06'
data['c06.grant.json']=b'pair synthetic'
grant=sha(data['c06.grant.json'])
for tag in ('p07','c07','p08','c08'):
 ref=tag[0]+'06'
 old=json.dumps(dict(state='CLOSED',stage=ref,parent_exit=0,rows=36854,codes=[0,0] if ref[0]=='p' else [0],grant=sha((w/'grant06.json').read_bytes() if ref=='p06' else data['c06.grant.json']),begin=1,end=3710*10**9+1)).encode()
 old=b'local\n'+old
 z=dict(state='CLOSED',stage=prev,parent_exit=0,rows=36854,codes=[0,0] if prev[0]=='p' else [0],grant=grant,closed=sha(('fixture'+tag).encode()))
 raw=('local\n'+json.dumps(z)+'\nadmit '+str(time.time())+' room_after_8 9999\nGPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 610.57.04, 32133 MiB, 0 %\n0\n').encode()
 with patch.object(Path,'open',op),patch.object(sys,'argv',['fixture',tag,'999999',sha(raw),'999998',sha(old)]),patch('builtins.print',lambda *a:None):
  exec(compile(s,'fixture','exec'),dict(__file__=str(w/'follow.py')))
 grant=sha(data[tag+'.grant.json'])
 assert grant.encode() in data['issue_'+tag+'.sh'] and grant.encode() in data['stage_'+tag+'.sh']
 assert (tag+'.receipt').encode() in data['issue_'+tag+'.sh']
 assert json.loads(data[tag+('.priority.json' if tag[0]=='p' else '.grant.json')])['duration_ns']==67*60*10**9
 issued=json.loads(data[tag+'.grant.json'])
 assert issued['expires_ns']==1797770400000000000 and issued['review_sha']=='ed807e0faca9363215ad82027638969c67579322f48e9d33c5984ee07566bf00'
 assert issued['schedule']=='0da4da1e4d73c44ea8199f7efef81b3558b6b38398e633f12a8da6fe0727949a'
 assert issued['sharing']=='078a92eb40468cede1318855dbf75a6d752f25d52586754dd71891079aee3561'
 if tag[0]=='p':
  slot=json.loads(data[tag+'.priority.json'])
  assert slot['expires_ns']==issued['expires_ns'] and slot['priority_proof']==issued['schedule'] and slot['sharing']==issued['sharing']
  assert sha(data[tag+'.priority.json'])==issued['priority_sha']
 prev=tag
 print('in-memory synthetic preparation and receipt binding',tag,'OK')
