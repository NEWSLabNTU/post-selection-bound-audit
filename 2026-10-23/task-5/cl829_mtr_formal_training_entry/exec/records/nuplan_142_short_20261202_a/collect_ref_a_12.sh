cd /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a || exit 1
python3 -B - <<'PY'
import base64,hashlib,json
from pathlib import Path
root=Path.cwd()
for glob in ['runs/*-c/RUN_LINEAGE.jsonl', 'runs/*-c/runs/*/step_log_rank0.jsonl', 'runs/*-c/runs/*/exposure_rank0.jsonl', 'runs/*-c/runs/*/timing_rank0.jsonl', 'runs/*-c/verification_records.jsonl']:
 for p in sorted(root.glob(glob)):
  if p.is_file():
   b=p.read_bytes(); print(json.dumps([str(p.relative_to(root)),hashlib.sha256(b).hexdigest(),base64.b64encode(b).decode()]))
PY
