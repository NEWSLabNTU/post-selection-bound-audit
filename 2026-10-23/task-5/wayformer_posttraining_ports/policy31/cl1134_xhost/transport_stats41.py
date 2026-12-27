"""Retrospective only. Compute throughput and expose scaling limits, not a tolerance."""
from pathlib import Path
from datetime import datetime
import csv,json,hashlib,shutil,sys
q=Path(__file__).resolve().parent
t=q.parents[2]
d=q/'records'
sha=lambda x:hashlib.sha256(x).hexdigest()
with (d/'pc_files41.tsv').open('x',encoding='utf8',newline='\n') as f:
 def row(role,p,b=None,part='full'):
  print(role,p.relative_to(t),part,sha(p.read_bytes() if b is None else b),sep='\t',file=f)
 print('role','path','scope','sha256',sep='\t',file=f)
 b=t/'cl788_wayformer_ledger_stage_b'
 for k in ['code/production_ledger_r6.py','code/production_ledger_r3.py','code/model.py','code/run_stage_b_r6.py','records/full02_r6_package/CL788_FULL02_R6.tar','records/s20261006_formal_first_readback/formal_gpu.json','records/s20261006_formal_first_readback/model_check.json','records/s20261006_formal_first_readback/formal_complete.json','records/FULL02_FORMAL06_SOURCE_RAW.txt','records/S07_FORMAL_AVAILABLE_BINDINGS_20261205.json','records/rehearsal_r5_exec_01/formal/formal.r5.gpu.json']:
  row('P2/P4' if k.startswith('code/') or 'package/' in k or k.endswith('/formal_gpu.json') else 'context',b/k)
 import tarfile
 z=b/'records/full02_r6_package/CL788_FULL02_R6.tar'
 with tarfile.open(z) as arc:
  k='cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json'
  row('P2',z,arc.extractfile(k).read(),k)
 training=t/'cl471_wayformer_training'
 p=training/'remote/ssh142_log/2829_10.2.15.142/stdout.txt'
 with p.open('rb') as g:row('P2',p,b''.join(g.readline() for _ in range(10)),'lines 1 to 10 only')
 launch=json.loads((q/'inputs41/20261006.json').read_bytes())['fields']
 for key,base in [('bound_source_sha256',training/'records/s11_fixtures/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch'),('entry_code_sha256',training/'entry')]:
  for n in launch[key]['value']:row('P2',base/n)
 for p in sorted((training/'cl787_stage_a/wfledger').glob('*.py')):row('P1/P2',p)
 for n in ['remote/ssh142.py','remote/known_hosts_142','remote/ckpt_forward.py','remote/make_config_v2.py','entry_v2/entry_checkpoint.py','entry_v2/entry_config.py','entry_v2/entry_env.py','entry_v2/train_entry.py','cl787_stage_a/README.md','cl787_stage_a/SHA256SUMS_CODE.txt','REPORT_CL787_STAGE_A_20261130.md']:
  row('context' if 'ssh142' not in n and 'known_hosts' not in n else 'P1',training/n)
 for n in ['cl1025_postfit/cl1120_rosters/read142.sh','cl1025_postfit/cl1120_rosters/records/raw.txt','cl1116_xhost/REPORT_CL1116_STEP1_READONLY_A01.md','cl1134_xhost/records/route_sources_a02.tsv']:
  row('context',q.parent/n)
receipts=list(csv.DictReader((d/'ssh41.tsv').open(),delimiter='\t'))
for tag in ['weight','sample','cache']:
 def kind(s):
  if tag=='weight':return 'transfer41_202610' in s
  return 'records/'+tag in s or 'transfer41_'+tag in s
 selected=[r for r in receipts if kind(r['script'])]
 first=datetime.fromisoformat(selected[0]['start'])
 last=datetime.fromisoformat(selected[-1]['end'])
 print(tag,len(selected),first,last,(last-first).total_seconds())
for target in ['241','243']:
 print('host',target,sum(r['host']==target for r in receipts))
ref=json.loads((q/'refs41.json').read_bytes())
indices=json.loads((q/'subset41.json').read_bytes())['indices']
sample=sum(r[1]*7226 for a in ref.values() for i,r in enumerate(a) if i in indices)
full=sum(r[1]*7226 for a in ref.values() for r in a)
zipbytes=sum(p.stat().st_size for p in (q/'inputs41').glob('sample_*.zip'))
print('sample arrays',sample,'archive bytes',zipbytes,'all',full,'non-sample',full-sample)
print('PC available',shutil.disk_usage(q).free,'large-difference path worst raw times five before logs etc',(full-sample)*5)
print('sample full cost illustration at observed end-to-end seconds',int((full-sample)/sample*(datetime.fromisoformat(next(r['end'] for r in reversed(receipts) if 'transfer41_sample_' in r['script']))-datetime.fromisoformat(next(r['start'] for r in receipts if 'records/sample_' in r['script']))).total_seconds()))
print('absolute times are PC clocks')
print('offline PASS lines',sum(x.endswith('PASS') for x in (d/'test41.txt').read_text().splitlines()))
