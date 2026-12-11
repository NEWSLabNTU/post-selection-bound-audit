"""Local review: no remote calls, no candidate main(), no overwrite of delivery."""
from pathlib import Path
import ast,base64,hashlib,json,runpy,re
T=Path(__file__).resolve().parents[2];D=T/'cl722_mtr_trial_dispatch';R=D/'records/supp11_20261201'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p,prefix):return [json.loads(l[len(prefix):]) for l in p.read_text(encoding='utf-8-sig').splitlines() if l.startswith(prefix)]
p=D/'DELIVERY_CL722_SUPPLEMENT_11_LOCAL_REPAIRS_20261201_r2.md'
assert sha(p)=='68e299b1e4cb530bd0cd25315071a446f5c88525d62c8e8f01b6ff5337955a08'
n=0
for line in p.read_text(encoding='utf-8-sig').splitlines():
 f=[s.strip() for s in line.split('|')]
 if len(f)==4 and f[1]=='sha':
  q=T/f[2].removeprefix('T5\\').replace('\\','/');assert sha(q)==f[3],str(q);n+=1
receipt=(D/('CLAIMS_'+p.stem+'.txt')).read_text(encoding='utf-8-sig')
assert sha(p) in receipt and receipt.strip().endswith('RESULT: PASS')
print('DELIVERY_BINDINGS_PASS',n)
for label in ('142_completed_readback','142_batch12_readback_r2','142_bound_mark','241_process_chain','241_trial_status'):
 meta=json.loads((R/(label+'_meta.json')).read_bytes());assert meta['rc']==0
 for kind in ('stdout','stderr'):
  assert sha(R/(label+'_'+kind+'.txt'))==meta[kind+'_sha256']
 print('RECEIPT_PASS',label)
plan=json.loads((R/'resume_binding_r3.json').read_bytes());diag=json.loads((R/'nuplan_guard_diagnosis.json').read_bytes())
ledger=[json.loads(l) for l in (D/'records/supp08_09_20261201/relay_resume_candidate_events.jsonl').read_bytes().splitlines()]
w=[r for r in ledger if r.get('batch')=='train-s02-batch-0012' and r['event']=='guard_window']
lower=[r for r in ledger if r.get('batch')=='train-s02-batch-0012' and r['event']=='cap_lowered']
assert diag['visible_windows']==w and diag['limit_changes']==lower
assert all(r['observation']['baseline']==plan['original_baseline']==diag['original_baseline'] for r in w)
print('HISTORY',json.dumps(dict(windows=len(w),reductions=len(lower),baseline=plan['original_baseline'],last_offset=w[-1]['observation']['during']['offset'])))
land=rows(R/'142_completed_readback_stdout.txt','SUPP10_NUPLAN_LANDED ')
assert {r['batch']:r for r in land if r['status']=='verified'}==plan['verified']
sources=rows(D/'records/supp07_20261201/243_r2_stdout.txt','SUPP07_BATCH_ONE ')+rows(D/'records/supp07_20261201/243_r2_stdout.txt','SUPP07_PRODUCT ')
assert {r['label']:r['files'] for r in sources}==plan['files']
b,=rows(R/'142_batch12_readback_r2_stdout.txt','SUPP10_BATCH12_GUARD_STOP ')
assert b['binding']==plan['files'][b['batch']]
for name,fact in b['binding'].items():
 parts=[r for r in b['chunk_receipts'] if r['name']==name]
 assert sorted(r['offset'] for r in parts)==list(range(0,fact['bytes'],128*2**20))
 assert sum(r['bytes'] for r in parts)==fact['bytes']
print('LANDING',len(plan['verified']),sum(len(r['files']) for r in plan['verified'].values()),'BATCH12',len(b['chunk_receipts']),sum(r['bytes'] for r in b['chunk_receipts']))
print('CURRENT_MARK',json.dumps(rows(R/'142_bound_mark_stdout.txt','SUPP08_RELAY_142 ')[0]))
for name,expected_names in [('stage_womd_r3_241.sh',['womd_owner_mount_241_r3.py','controller_binding_r3.json','womd_switch_r3_241.py']),('stage_relay_r3_142.sh',['relay_receipt_142_r3.py','resume_binding_r3.json'])]:
 text=(R/name).read_text();payloads=re.findall(r'base64.b64decode\((b[\'\"][A-Za-z0-9+/=]+[\'\"]), validate=True\)',text)
 assert len(payloads)==len(expected_names)
 for payload,target in zip(payloads,expected_names):assert base64.b64decode(ast.literal_eval(payload),validate=True)==(R/target).read_bytes()
 print('STAGE_EXACT',name,expected_names)
 print('STAGE_SHELL',re.sub(r'data = base64.b64decode\([^\n]+','data = <verified local payload>',text))
ns=runpy.run_path(str(R/'check_supp11_candidates_r2.py'),run_name='review_without_main')
for name in ('check_chain','check_windows','check_verifier','check_packaging'):ns[name]()
assert ns['RESULTS']==json.loads((R/'acceptance_results.json').read_bytes())['cases']
print('INDEPENDENT_CASES_PASS',len(ns['RESULTS']))
for name in ('relay_io.py','relay_transfer_r3.py','supp04_relay_subset.py','supp06_relay_pc_r2.py'):
 print('DEPENDENCY_HASH',name,sha(D/name))
print('ALL_REVIEW_CHECKS_PASS')
