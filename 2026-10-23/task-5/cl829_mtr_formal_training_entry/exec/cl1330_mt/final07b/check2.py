"""07B only. PC synthetic receipts and coverage. No remote entry."""
from pathlib import Path
import sys,types,json,os,hashlib
from unittest.mock import patch
d=Path(__file__).resolve().parent
sys.path[:0]=[str(d/'exception30'),str(d)]
sys.modules.setdefault('pwd',types.ModuleType('pwd'))
from exception30 import recover as r,receive07b as rc
from exception30.gate_pc import canonical as enc,sha
old=json.loads((d.parent/'issue07.authority').read_bytes())
a=dict(old,scope='07B_SUPPLEMENT_ONLY',attempt='07B',previous=r.PREVIOUS,
 addendum='e598714a0e1989d9a1e8c5ee7f40eb5063e218aa7406c820d797a1b62bc98cba',
 owner07b='55f21567e54dff27e126c3c82848e677be3bf75c6fc360c2a0d0ee0e0e4ff2da',
 implementation=sha((d/'exception30/FILES.tsv').read_bytes()),independent_review=sha(b'PC fixture only'))
auth=sha(enc(a))
r.validate(a,auth)
for bad in [old,dict(a,previous={}),dict(a,owner07b=a['owner']),dict(a,independent_review=old['independent_review'])]:
 try:r.validate(bad,sha(enc(bad)))
 except (ValueError,KeyError):pass
 else:raise AssertionError('authorization')
assert r.OUT==rc.OUT and r.OUT!=r.PREV and rc.JOB.name=='MT_CL1330_07B'
print('authorization separation PASS; 4 refusals, distinct roots')
base=(d.parent/'fix07/synthetic2.py').read_text()
assert sha((d.parent/'fix07/synthetic2.py').read_bytes())=='5162acc7bc0fcf31f96a3093d5e741d9c4d8382266439b50d2bb011bc11aee07'
ns=dict(__file__=str(d/'fixture.py'))
exec(compile(base,'fixture','exec'),ns)
z=ns['out']
c=z['census']
c['windows']=5858;c['actions']=3150786;c['unique_max_actions']+=3150786-188
c['counts']['all'][0]=3150786
z.update(run=r.RUN,authority=auth,attempt='07B',previous=r.PREVIOUS)
z['private_sha']=sha(enc(z.pop('private_C')))
blob=enc(z)
files={rc.JOB/'authority.json':enc(a),r.OUT/'START':enc(a),r.OUT/'SUPPLEMENT':blob,rc.JOB/'EXIT':b'0\n',
 rc.JOB/'receipt':b'synthetic\nSEALED 07B '+sha(blob).encode()+b'\n'}
def stat(*args,**kwargs):return types.SimpleNamespace(st_uid=0)
with patch.object(Path,'resolve',lambda p,**kw:p),patch.object(Path,'stat',stat),patch.object(Path,'read_bytes',lambda p:files[p]),patch.object(Path,'is_file',lambda p:p in files),patch.object(os,'getuid',lambda:0,create=True),patch.object(os.path,'lexists',lambda p:p in files):
 v=rc.collect(auth)
 assert v['state']=='SEALED' and v['union']==2 and v['metrics']['actions']==3150786 and not v['release']
 assert v['C_exit']==1 and v['C_end']=='UNKNOWN' and 'private_sha' not in v
 files[rc.JOB/'EXIT']=b'1\n'
 assert rc.collect(auth)['state']=='HOLD'
 del files[rc.JOB/'EXIT']
 assert rc.collect(auth)['state']=='PENDING'
print('07B aggregate and final receipt PASS SEALED/HOLD/PENDING; coverage stubs; no permission or release')

