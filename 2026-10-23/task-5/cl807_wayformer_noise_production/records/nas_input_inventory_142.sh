#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader
findmnt -T /home/thsxw/labdrive_home -o TARGET,SOURCE,FSTYPE -n
exec /usr/bin/python3 -I -S -B - <<'PY'
from hashlib import sha256
import json,os
from pathlib import Path
from shutil import disk_usage

mount=Path('/home/thsxw/labdrive_home')
print('CL807_NAS_OWNER_LAYOUT',json.dumps(dict(root=str(mount),mode=oct(mount.stat().st_mode),
    writable=os.access(mount,os.W_OK),thsxw_branch_exists=(mount/'thsxw').exists(),
    thsxw_branch_writable=os.access(mount/'thsxw',os.W_OK),free_bytes=disk_usage(mount).free),sort_keys=True),flush=True)
src=Path('/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive')
raw=(src/'INDEX.json').read_bytes()
expected='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
if sha256(raw).hexdigest()!=expected:raise ValueError('accepted cache index differs')
doc=json.loads(raw)
files=[dict(name='INDEX.json',sha256=expected,bytes=len(raw))]
for row in doc['windows']:
    p=src/(row['window_id']+'.npz')
    files.append(dict(name=p.name,sha256=row['shard_sha256'],bytes=p.stat().st_size))
print('CL807_NAS_ACCEPTED_INVENTORY',json.dumps(dict(index_sha256=expected,windows=len(doc['windows']),
    files=files,total_bytes=sum(r['bytes'] for r in files),bindings=doc['bindings'],K=doc['K'],slots=doc['slots']),sort_keys=True),flush=True)
PY
