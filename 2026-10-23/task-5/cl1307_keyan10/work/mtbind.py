from context7 import *
import json
def obj(k):return json.loads(identify(k).read_bytes())
q=json.loads(row('ZM04',1).split(' ',1)[1])['membership']
m=q['membership'];a=obj('ZM02');r=readtsv(identify('OB44'))
assert len(r)==len(a['roots'])==100 and sum(int(x['h_count']) for x in r)==m['rows']==486484
roots=[('root_id','reference_rows','train_mtr_241','artifact','file_list_sha','complete_sha','identity_original_sha_only')]
for x,y in zip(a['roots'],r):
 v=x['reference'];z=x['mtr'];assert v['root_id']==y['root_id'] and v['h_count']==int(y['h_count'])
 roots.append((v['root_id'],v['h_count'],z['h5_path'],z['artifact_sha256'],z['file_list_sha256'],x['certificate']['sha256'],y['identity_original_sha256']))
if not (R/'mtr/ROOTS.tsv').exists():tab('mtr/ROOTS.tsv',roots)
else:assert [list(map(str,r))for r in roots]==[line.split('\t')for line in (R/'mtr/ROOTS.tsv').read_text('utf-8-sig').splitlines()]
names='seed run_identity epoch checkpoint_sha256 run_config_sha256 anchors_sha256 entry_sha256 mtr_source_sha256 nms_source_sha256'.split()
b=[tuple(names+['formal_ledger_path','membership','order','cfg_order_proof','cfg_evidence','run_evidence'])]
for i in range(3):
 u='ZM0'+str(6+i);w='ZM1'+str(2+i);v=obj(u)['model'];s=str(v['seed'])
 j=q['orders'][s]
 assert int(s)==20261006+i and v['epoch']==40 and j['rows']==m['rows']
 expected=a['reference_orders'][s]['reference_manifest_sha256']
 assert j['reference_expected_sha256']==expected and (expected==j['reference_replay_sha256'] if i<2 else expected is None)
 if i==1:
  assert row(w,1).startswith(v['checkpoint_sha256']) and row(w,6).startswith(v['run_config_sha256'])
  assert v['run_config_sha256'] in row('ZM17',2)
  assert obj('ZM15')['mtr']['order']['sha256']==j['sha256']
  proof='a0008_DIGEST_ONLY;earlier_a0004_order_match'
 else:
  assert sha(identify(w))==v['run_config_sha256'] and obj(w)['mtr']['order']['sha256']==j['sha256']
  proof='exact_config_order_match'
 b.append(tuple([v[n]for n in names]+[v['checkpoint'],m['sha256'],j['sha256'],proof,w,u]))
tab('mtr/BINDINGS.tsv',b)
print(len(roots)-1,len(b)-1,sha(R/'mtr/BINDINGS.tsv'))
