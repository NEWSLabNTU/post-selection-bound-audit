from context6 import *
from datetime import datetime
import json,os
D=T/'cl1307_keyan10'
W=D/'work'
pre=D/'PC_H0_CL1307.tsv'
assert sha(pre)=='f24e480a76ec431616735a4e3e06623076948c5b5a69b816b79ab26fa24e89ca'
rows=readtsv(pre);assert len(rows)==2
for r in readtsv(R/'work/h.refs'):
 assert sha(Path(r['path']))==r['sha256']
assert all(k in {r['code'] for r in readtsv(R/'work/h.refs')} for k in ['HH40','HH13','HH14','HH15','HH28','A27','A49','OB11'])
now=datetime.now().astimezone().isoformat(timespec='seconds')
ledger=['run\trole\tdispatch_turn\tresult\touter_rc\tinvocations\tmetadata_items\tstart\tend\tadmin_close\tbasis\tsha256\tuse\tformal\tQ6']
for n,(i,pin,r) in enumerate(zip([5,2],['e055465b5c41601ff88b8a3edd127a7ea5ff79533878b5fd54f8998e08f45645','afccb78791759482bb9150225226ba52af8dc9220d637f463d9ea0491f1c786e'],rows)):
 a=json.loads((W/('dispatch%d.json'%i)).read_bytes())
 assert a['threadId']==r['thread'] and r['run'] in a['message']
 assert r['owner_lines105_133_sha256_file']==sha(D/'OWNER_CL1307.txt') and r['SIGN_H0_sha256']==sha(identify('OB48')) and r['sha256_stdin']==sha(identify('OB11'))
 p=D/['RECEIPT_H0_heldout_CL1307.json','RECEIPT_H0_COMBO_CL253.txt'][n]
 assert sha(p)==pin
 t=p.read_text("utf8")
 for key in ['run','role','thread','host','argv','sha256_stdin']:assert r[key] in t
 if not n:
  v=json.loads(t);assert v['outer_exit']==0 and v['result']=='METADATA_MATCH' and 'confirm current' in v['statement']
  st,en=v['start_Taipei'],v['end_Taipei']
 else:
  assert 'METADATA_MATCH | outer exit 0' in t and 'confirms continuing' in t
  st,en=re.findall(r'2026-12-16T[0-9:]+\+08:00',t)
 assert r['registered_Taipei']<st<=en<=now
 ledger.append('\t'.join([r['run'],r['role'],a['turnId'],'METADATA_MATCH','0','1',str([9,3][n]),st,en,now,p.name,pin,'current custody liaison only, closed, no retry','0','0']))
b=('\n'.join(ledger)+'\n').encode()
end=D/'H0_CLOSED.tsv'
with end.open('xb') as f:f.write(b);f.flush();os.fsync(f.fileno())
assert end.read_bytes()==b
print(sha(end),now)
