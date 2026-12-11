"""Local-only CL722 stop evidence audit. No SSH, data loading or executor main()."""
from pathlib import Path
import ast,hashlib,json,csv,re,collections
T=Path(__file__).resolve().parents[2];D=T/'cl722_mtr_trial_dispatch';R=D/'records/supp10_20261201'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def objects(p,prefix):return [json.loads(l[len(prefix):]) for l in p.read_text(encoding='utf-8-sig').splitlines() if l.startswith(prefix)]
report=D/'STOP_CL722_SUPP10_NUPLAN_GUARD_AND_WOMD_WAIT_20261201_r2.md'
for line in report.read_text(encoding='utf-8-sig').splitlines():
 f=[s.strip() for s in line.split('|')]
 if len(f)==4 and f[1]=='sha':
  p=T/f[2].removeprefix('T5\\').replace('\\','/');assert sha(p)==f[3],str(p)
print('STOP_BINDINGS_PASS',sha(report))
receipt=D/'CLAIMS_STOP_CL722_SUPP10_NUPLAN_GUARD_AND_WOMD_WAIT_20261201_r2.txt'
assert sha(report) in receipt.read_text(encoding='utf-8-sig') and receipt.read_text(encoding='utf-8-sig').strip().endswith('RESULT: PASS')
for label in ('241_vpn_restored_status01','142_vpn_restored_status01'):
 meta=json.loads((R/(label+'_meta.json')).read_bytes())
 for kind in ('stdout','stderr'):
  assert sha(R/(label+'_'+kind+'.txt'))==meta[kind+'_sha256']
 print('LATEST_RECEIPT',label,meta.get('rc'))
rows=list(csv.DictReader((R/'nuplan_guard_stop_142_verified_paths.tsv').read_text().splitlines(),delimiter='\t'))
land=objects(R/'142_guard_stop_landing_stdout.txt','SUPP10_NUPLAN_LANDED ')
facts={r['batch']:r for r in land if r['status']=='verified'}
assert len({(r['batch'],r['file']) for r in rows})==len(rows)
for r in rows:
 f=facts[r['batch']];assert f['files'][r['file']]=={'bytes':int(r['bytes']),'sha256':r['sha256']};assert f['paths'][r['file']]==r['path_142']
print('LANDED',len(facts),len(rows),sum(int(r['bytes']) for r in rows))
b,=objects(R/'142_batch12_guard_stop_stdout.txt','SUPP10_BATCH12_GUARD_STOP ')
for name,fact in b['binding'].items():
 part=sorted((r for r in b['chunk_receipts'] if r['name']==name),key=lambda r:r['offset'])
 assert [r['offset'] for r in part]==list(range(0,fact['bytes'],128*2**20))
 assert all(r['bytes']==min(128*2**20,fact['bytes']-r['offset']) for r in part)
print('BATCH12',len(b['chunk_receipts']),sum(r['bytes'] for r in b['chunk_receipts']),b['assembled_files'],b['certified'])
events=[json.loads(l) for l in (D/'records/supp08_09_20261201/relay_resume_candidate_events.jsonl').read_text().splitlines()]
waves=[r for r in events if r.get('event')=='wave' and r.get('batch')==b['batch']]
actual={(c['name'],c['offset']):c for r in waves for c in r['chunks']}
assert all(actual[(r['name'],r['offset'])]==r for r in b['chunk_receipts'])
print('LEDGER_CHUNK_MATCH',len(actual))
last=[json.loads(l) for l in (R/'241_vpn_restored_status01_stdout.txt').read_text().splitlines() if l.startswith('{')][-1]
print('WOMD_CLASSIFICATIONS',json.dumps(last,sort_keys=True))
tree=ast.parse((R/'womd_owner_mount_241_r2.py').read_text())
keep=[]
for n in tree.body:
 if isinstance(n,ast.FunctionDef) and n.name in ('sha','classify','timing_flag'):keep.append(n)
 if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ('GROUP','CL739','TRAINING','TIMING_FLAGS') for t in n.targets):keep.append(n)
ns={'re':re,'hashlib':hashlib};exec(compile(ast.Module(body=keep,type_ignores=[]),'saved_classifier','exec'),ns)
pre=objects(R/'241_preflight_stdout.txt','SUPP10_OWN_PROCESS ')
for p in pre:
 if p['pid'] in (1095933,1095936):
  c=ns['classify'](p['pid'],p['cmdline'],p['gpu_compute']);assert c['category']=='cl739_wait';print('REPRODUCED_PARENT_WAIT',json.dumps(c,sort_keys=True))
print('ALL_AUDIT_CHECKS_PASS')
for p in [report,R/'241_vpn_restored_status01_stdout.txt',R/'142_vpn_restored_status01_stdout.txt',R/'status_womd_r2_241.sh',R/'nuplan_readback_142.sh',R/'142_batch12_guard_stop_request.txt',D/'SUPPLEMENT_09_CL722_WOMD_VIA_OWNER_MOUNT.md']:
 print('HASH',str(p.relative_to(T)),sha(p))
