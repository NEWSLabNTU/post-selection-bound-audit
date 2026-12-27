"""PC verification of synthetic envelopes and already logged deployment observations."""
from pathlib import Path
import json,hashlib
z=Path(__file__).resolve().parent
root='/home/thsxw/cl788/cl1229_synth_r2/'
L=z.parents[3]/'cl131_post_seed2_tools/phase_b/ssh_log'
def h(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_bytes())
def put(name,b):
 with (z/name).open('xb') as f:f.write(b)
 print(name,h(b))
def canonical(x,sort=True):return (json.dumps(x,sort_keys=sort,separators=(',',':'))+'\n').encode()
evidence={}
def log(n,cmd):
 folder=L/(str(n)+'_10.4.42.241')
 m=read(folder/'meta.json')
 assert m['rc']==0 and m['host']=='10.4.42.241' and m['n']==n
 assert m['request_sha256']==h((z/(cmd+'.sh')).read_bytes())
 out=(folder/'stdout.txt').read_bytes()
 assert h(out)==m['stdout_sha256'] and (folder/'stderr.txt').read_bytes()==b''
 evidence[n]=dict(m,metadata=str(folder/'meta.json'),metadata_sha=h((folder/'meta.json').read_bytes()))
 return out.decode().splitlines()
a=log(9049,'place');b=log(9050,'run');log(9051,'collect');c=log(9052,'collect')
assert a[-1]=='PLACED' and b[-1]=='DISPATCHED'
landing=read(z/'landing.json')
assert len(landing)==len({r['target'] for r in landing})==48
for r in landing:
 path=r['target'];assert path.startswith(root)
 name=path[len(root):]
 assert a.count('PRE '+name+' MISSING')==1
 assert h(Path(r['local']).read_bytes())==r['expected']
 assert h(Path(r['source']).read_bytes())==r['source_sha256'] if r['source_sha256'] else True
 for field,lines in [('landed',a),('before_run',b)]:
  (r[field],)=[line.split()[2] for line in lines if line.startswith('CHECK '+name+' ')]
  assert r[field]==r['expected']
 r.update(pre='MISSING',status='MATCH')
status,rh,raw=c[0].split(' ',2)
assert status=='RESULT' and h((raw+'\n').encode())==rh
audit=('\n'.join(c[2:-1])+'\n').encode()
assert c[1]=='AUDIT '+h(audit)
res=json.loads(raw)
assert res['status']=='SYNTHETIC_PASS' and res['system']==20261229 and res['exact_bytes_equal'] and res['sha_equal']
assert res['manifest']==read(z/'package/platform.json')['manifest']
A,B=res['runs']
assert A['normalized']==B['normalized']
diff=[k for k in A['receipt'] if A['receipt'][k]!=B['receipt'][k]]
assert diff==['launch_id','receipt_utc']
keys='schema entry_version launch_id system status exit_status code_manifest_sha256 binding_sha256 input_sha256 h5_sha256 fold_counts_days_recordings_windows_replaceable p10_to_p3_fallbacks nonfinite_flag n6_1se_m handoff_sha256 receipt_utc'.split()
saved={'result.json':(raw+'\n').encode(),'audit.txt':audit}
for r,tag in zip((A,B),('trial_A','trial_B')):
 x=r['receipt']
 assert x['status']=='SUCCESS' and x['launch_id']==tag and x['system']==20261229 and x['exit_status']==0 and x['h5_sha256'] is None
 assert x['binding_sha256']==res['binding'] and x['code_manifest_sha256']==res['manifest']
 assert sum(n[2] for n in x[keys[10]])==77
 assert r['sealed_permissions_restored'] and r['bytes']==A['bytes'] and r['arrays']==A['arrays']
 assert ('ACCEPT '+tag+' '+x['handoff_sha256']) in audit.decode().splitlines()
 y={k:x[k] for k in keys}
 assert x==y
 y['input_sha256']={k:x['input_sha256'][k] for k in 'features_manifest folds_csv ledger_header ledger_index cache_index eval_window_list'.split()}
 rb=canonical(y,False)
 sb=canonical(dict(schema='cl449-seal-v1',handoff_sha256=x['handoff_sha256'],entry_version=x['entry_version'],launch_id=tag,system=x['system'],sealed_utc=x['receipt_utc']))
 assert h(rb)==r['receipt_sha256'] and h(sb)==r['envelope_sha256']
 saved[tag+'_receipt.json']=rb
 saved[tag+'_envelope.json']=sb
print('diff',diff,'handoff',A['receipt']['handoff_sha256'])
for n,v in saved.items():put(n,v)
put('deployment.json',canonical(dict(cl=1229,role='isolated 241 simulation',reviewer='Wayformer executor',logs=evidence,rows=landing,landing_inventory_sha=h((z/'landing.json').read_bytes()),matched=48,missing_after=0,conflicts=0,production_authorized=False,receipt_differences=diff,host_result_sha=rh)))
