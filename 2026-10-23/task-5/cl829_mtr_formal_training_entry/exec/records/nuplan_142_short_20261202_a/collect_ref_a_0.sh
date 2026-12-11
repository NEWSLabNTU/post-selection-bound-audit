cd /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a || exit 1
python3 -B - <<'PY'
import base64,hashlib,json
from pathlib import Path
root=Path.cwd()
for glob in ['runs/*/RUN_LINEAGE.jsonl', 'runs/*/runs/*/timing_rank0.jsonl', 'runs/*/runs/*/step_log_rank0.jsonl', 'runs/*/runs/*/exposure_rank0.jsonl', 'runs/*/runs/*/sample_manifest.jsonl', 'runs/*/runs/*/parameter_names.json', 'stdout.log', 'stderr.log']:
 for p in sorted(root.glob(glob)):
  if p.is_file():
   b=p.read_bytes(); print(json.dumps([str(p.relative_to(root)),hashlib.sha256(b).hexdigest(),base64.b64encode(b).decode()]))
PY
