"""Local evidence recomputation; never imports executor code or connects remotely."""
from pathlib import Path
import hashlib,json,csv,re,collections
T=Path(__file__).resolve().parents[2]
E=T/'cl829_mtr_formal_training_entry/exec'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p): return json.loads(p.read_bytes())
reports=['DELIVERY_CL829_RECOVERY_CLOSEOUT.md','DELIVERY_CL829_WOMD_ATTRIBUTION_RECOVERY.md','DELIVERY_CL829_NUPLAN_MEMBERSHIP_RECOVERY.md','DELIVERY_CL829_WRITE_SCOPE_RECOVERY_PREP.md']
checked={}
for name in reports:
 p=E/name;s=p.read_text(encoding='utf-8-sig');h=sha(p)
 receipts=list(E.glob('CLAIMS_'+p.stem+'*.txt'))
 assert any(h in r.read_text(encoding='utf-8-sig') and r.read_text(encoding='utf-8-sig').strip().endswith('RESULT: PASS') for r in receipts), name
 for line in s.splitlines():
  fields=[f.strip() for f in line.split('|')]
  if len(fields)==4 and fields[1] in ('sha','exec'):
   q=T/fields[2].removeprefix('T5\\').replace('\\','/')
   assert sha(q)==fields[3],str(q)
   checked[str(q.relative_to(T))]=sha(q)
 print('DELIVERY_RECEIPT',name,h,'PASS')
idx=js(E/'records/recovery_delivery_index.json')
for a in idx['artifacts']:
 p=E/a['path'];assert p.stat().st_size==a['bytes'] and sha(p)==a['sha256'],a['path']
print('INDEX_BOUND',len(idx['artifacts']))
for domain in ('womd_attribution_completed_241','nuplan_membership_completed_243'):
 d=E/'records'/domain;r=js(d/'source_exit.json');assert r['exit_code']==0
 for f in ('stdout','stderr'):
  p=d/('full_'+f+'.txt');assert sha(p)==r[f+'.txt'],str(p)
 print('CPU_EXIT',domain,r['pid'],r['exit_code'])
d=E/'records/womd_attribution_completed_241';s=js(d/'summary.json')
rows=[json.loads(l.split(' ',1)[1]) for l in (d/'full_stdout.txt').read_text().splitlines() if l.startswith('SUPP06_EXTRA_KEYS_PROGRESS ')]
assert rows==s['shards'];assert len({r['shard'] for r in rows})==len(rows)
tab=list(csv.DictReader((d/'womd_extra_mtr_training_keys.tsv').read_text().splitlines(),delimiter='\t'))
assert sha(d/'womd_extra_mtr_training_keys.tsv')==s['table_sha256']
assert len({(r['shard'],r['mtr_record_key']) for r in tab})==len(tab)==s['records']
counts=dict(collections.Counter(r['cl211_scene_skip'] for r in tab));assert counts==s['classification_counts']
by=collections.Counter(r['shard'] for r in tab);assert all(by[r['shard']]==r['extra_mtr_keys'] for r in rows)
print('WOMD_RECOMPUTED',json.dumps(dict(shards=len(rows),reference=sum(r['cl211_records'] for r in rows),mtr=sum(r['mtr_records'] for r in rows),missing=sum(r['cl211_only_keys'] for r in rows),extra=len(tab),classification=counts),sort_keys=True))
d=E/'records/nuplan_membership_completed_243';c=js(d/'complete.json')
rows=[]
for l in (d/'full_stdout.txt').read_text().splitlines():
 if l.startswith('{'):
  r=json.loads(l)
  if 'root_id' in r: rows.append(r)
assert len({r['root_id'] for r in rows})==len(rows)
print('NUPLAN_RECOMPUTED',json.dumps(dict(batches=len(rows),reference=sum(r['reference'] for r in rows),mtr=sum(r['mtr'] for r in rows),reference_only=sum(r['reference_only'] for r in rows),mtr_only=sum(r['mtr_only'] for r in rows)),sort_keys=True))
print('NUPLAN_COMPLETE',json.dumps(c,sort_keys=True))
inv=js(E/'records/recovery_trace_inventory_r2.json');ipc=js(E/'records/scope_recovery_ipc_evidence.json');traces={}
for item in inv['invocations']:
 p=Path(item['trace_path']);assert sha(p)==item['trace_sha256'];traces[item['invocation']]=p.read_text().splitlines()
total=0
for item in ipc['historical_invocations_with_named_ipc']:
 lines=traces[item['invocation']]
 unique=set()
 for call in item['namespace_calls']:
  assert lines[call['line']-1]==call['raw'];assert re.search(r'= (?:0|[1-9][0-9]*)$',call['raw'])
  unique.add((call['line'],call['raw']))
 total+=len(unique)
print('HISTORY_CHECK',json.dumps(dict(traces=len(traces),ipc_invocations=len(ipc['historical_invocations_with_named_ipc']),ipc_calls=total,historical_scope_pass=inv['historical_scope_pass']),sort_keys=True))
local=(E/'records/scope_recovery_local_tests_v1.txt').read_text()
cases=[json.loads(l.split(' ',1)[1]) for l in local.splitlines() if l.startswith('LOCAL_RECOVERY_CASE ')]
assert all(c['expected']==c['observed'] for c in cases)
print('LOCAL_CASES',len(cases),'TARGET_NOT_TESTED')
print('SOURCE_HASHES',json.dumps({p.name:sha(p) for p in E.glob('*.py') if p.name in ['prepare_womd_membership_241.py','run_womd_membership_241.py','prepare_cluster_cpu_job.py','run_cluster_cpu_stage.py','run_durable_cpu_job.py','build_membership.py','reference_order.py']},sort_keys=True))
print('ALL_LOCAL_CHECKS_PASS')
