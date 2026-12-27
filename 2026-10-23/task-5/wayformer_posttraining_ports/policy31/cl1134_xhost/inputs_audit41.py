"""No SSH. Reconcile local, launcher environment and historical bindings from saved outputs."""
import json,hashlib,re
from pathlib import Path
q=Path(__file__).resolve().parent
t=q.parents[2]
d=t/'cl131_post_seed2_tools/phase_b/ssh_log'
def sha(b):return hashlib.sha256(b).hexdigest()
lines=(d/'7474_10.4.42.243/stdout.txt').read_text().splitlines()
packages=[l.split() for l in lines if l.startswith('PACKAGE ')]
e=json.loads((q/'inputs41/packages41.json').read_bytes())
assert {x[1] for x in packages}==set(e)
with (q/'RECORD41.tsv').open('x',encoding='utf8',newline='\n') as f:
 print('package','production_version','observed_version','production_sha256','observed_sha256','matches','actual_path',sep='\t',file=f)
 for _,name,v1,v2,h1,h2,eq,path in sorted(packages):
  assert (v1,h1)==(e[name]['version'],e[name]['record_sha256']) and str((v1,h1)==(v2,h2))==eq
  print(name,v1,v2,h1,h2,eq,path,sep='\t',file=f)
print('versions equal',sum(l[2]==l[3] for l in packages),'RECORD different',sum(l[4]!=l[5] for l in packages))
print('source, import, entry, config, ledger and pth checks',sum(l.startswith('IDENTITY') for l in lines),'exceptions',[l for l in lines if l.startswith('IDENTITY') and not l.endswith('True')])
print('declared RECORD digest',sha((q/'RECORD41.tsv').read_bytes()))
for l in (d/'7481_10.4.42.243/stdout.txt').read_text().splitlines():
 if l.startswith(('CPU','DIGESTS','STRICT','DIAGNOSTIC')):print(l)
cache=(q/'records/cache41.txt').read_text().splitlines()
print('compressed bytes',sum(int(l.split()[2]) for l in cache if l.startswith('CACHE ')))
print('cache transfer durations including audited SSH and local reads',sum(float(l.split()[-1]) for l in cache if 'seconds ' in l))
print('checkpoint 243 upload seconds',sum(float(l.split()[-1]) for l in (q/'records/put41.txt').read_text().splitlines() if 'seconds ' in l))
print('elapsed not including compression/audit file creation in PC relay')
for p in ['production_ledger_r6.py','model.py','production_ledger_r3.py','run_stage_b_r6.py']:
 print('read only',p,sha((t/'cl788_wayformer_ledger_stage_b/code'/p).read_bytes()))
print('production archive index only + binding member',sha((t/'cl788_wayformer_ledger_stage_b/records/full02_r6_package/CL788_FULL02_R6.tar').read_bytes()))
for p in ['records/rehearsal_r5_exec_01/formal/formal.r5.gpu.json','records/s20261006_formal_first_readback/formal_gpu.json']:
 print('read only',p,sha((t/'cl788_wayformer_ledger_stage_b'/p).read_bytes()))
