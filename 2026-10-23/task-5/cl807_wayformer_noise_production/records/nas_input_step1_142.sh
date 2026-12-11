#!/usr/bin/env bash
set -eu
nvidia-smi -L
findmnt -T /home/thsxw/labdrive_home -o TARGET,SOURCE,FSTYPE,OPTIONS -n
exec /usr/bin/python3 -I -S -B - <<'PY'
from datetime import datetime
from hashlib import sha256
import json,os
from pathlib import Path

root=Path('/tmp3/thsxw_wf/cl807/r4_scopefix_a03')
wave=root/'WAVE.json'
if sha256(wave.read_bytes()).hexdigest()!='46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c':raise ValueError('source WAVE changed')
doc=json.loads(wave.read_bytes())
cache=Path(doc['cache']['path'])
names=sorted(p.name for p in cache.iterdir())
print('CL807_NAS_SOURCE_NAMES',json.dumps(dict(files=len(names),first=names[:3],last=names[-3:])),flush=True)
for name in ('INDEX.json','CACHE_INDEX.json','HEADER.json'):
    p=cache/name
    if p.is_file():
        raw=p.read_bytes();meta=json.loads(raw)
        print('CL807_NAS_SOURCE_METADATA',json.dumps(dict(name=name,sha256=sha256(raw).hexdigest(),keys=sorted(meta) if isinstance(meta,dict) else None,head=meta if name=='HEADER.json' else None),sort_keys=True),flush=True)
mount=Path('/home/thsxw/labdrive_home')
task=mount/'wayformer_cl807'
print('CL807_NAS_MOUNT',json.dumps(dict(at=datetime.now().astimezone().isoformat(timespec='seconds'),mount_exists=mount.is_dir(),
    mount_resolved=str(mount.resolve()),mount_uid=mount.stat().st_uid,task_exists=task.exists(),task_is_dir=task.is_dir(),
    task_access_write=os.access(task,os.W_OK) if task.exists() else None,current_uid=os.getuid()),sort_keys=True),flush=True)
PY
