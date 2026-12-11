#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader
exec /usr/bin/python3 -I -S -B - <<'PY'
from hashlib import sha256
import json
from pathlib import Path

p=Path('/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/MTR_NUPLAN_S20261006_NAS_A0002.json')
raw=p.read_bytes()
if sha256(raw).hexdigest()!='844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24':raise ValueError('MTR live config identity changed')
doc=json.loads(raw)
fields=doc.get('fields',{})
selected={k:fields[k] for k in ('output_dir','run_identity','accelerator','devices','strategy','load_num_workers','deterministic','benchmark') if k in fields}
print('CL807_MTR_IDENTITY_CONFIG',json.dumps(dict(keys=sorted(doc),fields=selected,mtr_keys=sorted(doc.get('mtr',{}))),sort_keys=True),flush=True)
PY
