"""Offline identity checks and receipt reconciliation; no labels or server access."""
from pathlib import Path
import hashlib, json, re
ROOT=Path(__file__).resolve().parents[2]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_bytes())
documents=[
 'cl800_cl739_real_run_dispatch/GATE_CL800_REAL_RUN_DELIVERY_r2.md',
 'cl800_cl739_real_run_dispatch/READING_CL800_READOUT.md',
 'cl812_wayformer_s06_dev_scoring_prelaunch/DELIVERY_CL812_S08_PRODUCTION_PREPARATION.md',
 'cl812_wayformer_s06_dev_scoring_prelaunch/ACCEPTANCE_PLAN_CL812_S08_PRODUCTION_PREPARATION.md']
rows=[]
for relative in documents:
 p=ROOT/relative
 claims=[]
 for ident,typ,path,want in re.findall(r'^(C\d+) \| (sha|exec) \| (.*?) \| ([a-f0-9]{64})$',p.read_text(encoding='utf-8'),re.M):
  target=ROOT/path.removeprefix('T5\\').replace('\\','/')
  assert target.is_relative_to(ROOT)
  got=sha(target)
  assert got==want,(ident,str(target),want,got)
  claims.append(dict(id=ident,path=str(target),sha256=got))
 receipt=p.with_name('CLAIMS_'+p.stem+'.txt')
 receipt_text=receipt.read_text(encoding='utf-8-sig')
 assert receipt_text.rstrip().endswith('RESULT: PASS')
 assert 'draft sha256 after fill: '+sha(p) in receipt_text
 rows.append(dict(document=relative,sha256=sha(p),receipt_sha256=sha(receipt),bound_files=claims))
s=ROOT/'cl812_wayformer_s06_dev_scoring_prelaunch/records'
prep=read(s/'S08_PRODUCTION_PREPARATION.json')
inputs=read(s/'S08_INPUTS.json')
a1=read(s/'S08_PRODUCTION_A1.json')
assert prep['registration']['registration']['sha256']==inputs['plan_sha256']
for k in ('eval_windows','identities_sha256'):
 assert prep['a1'][k]==inputs['a1'][k]==a1[k]
assert prep['a1']['receipt']['sha256']==sha(s/'S08_PRODUCTION_A1.json')
assert prep['map']['windows']==prep['map']['unique_groups']==2915
assert prep['map']['build_receipt']['sha256']==inputs['build_sha256']
assert prep['map']['h5_sha256']==inputs['h5_sha256']
assert prep['map']['provenance']['sha256']==inputs['sidecar_sha256']
assert prep['log']['snapshot_sha256']==inputs['log_sha256']
for name,offset in [('base',1),('variant',2)]:
 row=prep['log'][name]
 assert row['number']==inputs['maximum']+offset
 events=[json.loads(x) for x in row['added'].splitlines() if x.startswith('{')]
 assert [(x['number'],x['event'],x['split']) for x in events]==[(row['number'],'reserved_before_open','synthetic'),(row['number'],'closed','synthetic')]
out=dict(status='PASS',scope='Source identity and stored S08 receipt consistency; not a new scientific readout or access release',documents=rows,
 s08=dict(eval_windows=a1['eval_windows'],groups=prep['map']['windows'],numbers=[prep['log'][k]['number'] for k in ('base','variant')]),script_sha256=sha(Path(__file__)))
print(json.dumps(out,ensure_ascii=False,indent=2))
