import re,json,hashlib
from pathlib import Path
roots=('cl788_wayformer_ledger_stage_b','cl807_wayformer_noise_production','cl1287_wf142_amend04_draft/r1','wayformer_posttraining_ports','cl471_wayformer_training/cl787_stage_a','cl1285_wf142_code_and_slot')
hit = re.compile(r'fixed_permutation_hold|control_record_utf8|control_protocol|read_bound_controls|\.controls\.json|controls_sha256|model_check\.step\.json|\b(?:run04|read04|bound_orders|forward_controls|lock_controls|lock_orders)\b')
for root in roots:
 for f in sorted(Path(root).rglob('*')):
  if not f.is_file() or f.suffix.lower() not in ('.py','.sh'): continue
  a=f.read_bytes()
  rows={str(i):sorted(set(hit.findall(line))) for i,line in enumerate(a.decode('utf8',errors='replace').splitlines(),1) if hit.search(line)}
  if rows: print(json.dumps([f.as_posix(),hashlib.sha256(a).hexdigest(),rows]))
