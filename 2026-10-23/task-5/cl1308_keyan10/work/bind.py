from context8 import *
import json
d=readtsv(identify('ZM19'))
q=json.loads(row('ZM04',1).split(' ',1)[1])['membership']
assert len(d)==3 and q['membership']['rows']==486484
for x,s,idk in zip(d,(20261006,20261007,20261008),('ZM06','ZM07','ZM08')):
 k=str(s);v=json.loads(identify(idk).read_bytes())['model'];j=q['orders'][k]
 assert x['seed']==k and x['run_evidence']==idk and v['epoch']==40
 assert j['rows']==486484 and j['sha256']==x['order'] and x['membership']==q['membership']['sha256']
 assert all(x[f]==str(v[f]) for f in ('run_identity','epoch','seed','checkpoint_sha256','run_config_sha256','nms_source_sha256','entry_sha256','mtr_source_sha256','anchors_sha256'))
 if s==20261007:
  p,h=row('XE05',2).split()
  assert row('ZM13',6).split()==[h,p] and h==v['run_config_sha256']==row('XE00',132)
  assert p==row('XE00',126) and all(x['run_identity'] in row('XE05',i) for i in (3,4))
  a=json.loads(row('XE05',9));assert a['sha256']==j['sha256'] and a['path'].endswith('/membership_v1/order_20261007.jsonl')
  assert j['sha256'] in row('XE05',7) and j['sha256'] in row('XE00',160)
  x.update(cfg_order_proof='exact_config_order_match',cfg_evidence='XE05')
 else:
  c=identify(x['cfg_evidence']);assert sha(c)==v['run_config_sha256'] and json.loads(c.read_bytes())['mtr']['order']['sha256']==j['sha256']
assert all(x['cfg_order_proof']=='exact_config_order_match' for x in d)
tab('mtr/BINDINGS.tsv',[tuple(d[0])]+[tuple(x.values())for x in d])
print('Bound all three configurations and order pins, no claim of historical consumption.',sha(R/'mtr/BINDINGS.tsv'))
