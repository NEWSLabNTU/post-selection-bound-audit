from context6 import *
import json,hashlib
def parse(j):
 loc,z=row('WW18',j).split(' ',1)
 return loc.removesuffix('/HEADER.json'),json.loads(z)
data={};evidence=[]
for n,k in enumerate(['OB24','CC12','CC13']):
 loc,j=parse(5+n*4)
 a=json.loads(identify(k).read_bytes())['segments'][0]
 m=readtsv(identify('OB45'))[n]
 ref,r=parse(4+n*4)
 assert a['output']==loc==m['F'] and a['reference']==ref
 assert r['receipt_sha256']==j['values']['reference_seal_sha256']
 assert a['config_sha256']==m['config_sha'] and a['seed']==j['seed']==int(m['seed'])
 # Reconstruct using the production manifest and reference, never take trial placeholders as evidence.
 a.update(reference_seal_sha256=r['receipt_sha256'],checkpoint_sha256=m['ckpt_sha'],landing_manifest_sha256=m['manifest_sha'])
 h=hashlib.sha256(json.dumps(a,sort_keys=True).encode()).hexdigest()
 assert j['values']['params_sha256']==h
 assert a['windows']==5858 and a['segment']=='actions'
 data[a['seed']]=dict(params=h,header=j['header_sha256'],**{k:a[k] for k in (
    'landing','checkpoint','config','action_cache','action_cache_index_sha256')})
 evidence.append((m['seed'],k,'WW18:'+str(4+n*4)+'-'+str(5+n*4),*data[a['seed']].values()))
assert len({(p['action_cache'],p['action_cache_index_sha256'])for p in data.values()})==1
assert row('CC07',32).split('sha256=')[1]==row('CC06',10).split('sha256=')[1].split()[0]
assert 'RESULT P2agg PASS' in row('CC07',31) and 'shards_pass=100 shards_fail=0' in row('CC06',111)
tab('wayformer/ORDER_SOURCE.tsv',[('seed','template','actual',*data[20261006]),*evidence])
out('wayformer/order_origin.py','# No run parameters. Identity only.\nSOURCE='+repr(data)+'\n')
print('3/3',sha(R/'wayformer/ORDER_SOURCE.tsv'))
