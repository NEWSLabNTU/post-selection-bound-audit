nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
nice -n 19 python3 -B - <<'PY'
from pathlib import Path
import json, hashlib, base64, gzip, datetime
root=Path('/mnt/evo/thsxw/womd_eval/formal_v1')
print('TIME',datetime.datetime.now().astimezone().isoformat())
for name in ('stage0/windows.jsonl','cache/WINDOWS.jsonl','EXCLUDED_INPUT_WINDOWS.jsonl','INPUT_SUMMARY.json'):
    p=root/name
    raw=p.read_bytes()
    print('INDEX',json.dumps(dict(name=name,size=len(raw),sha256=hashlib.sha256(raw).hexdigest(),gzip_b64=base64.b64encode(gzip.compress(raw)).decode())))
for n in [0,3,5,16,19,26,40,49,53,57,71,74,78,81,98,124,128,133,135,143]:
    p=root.parent/'raw/validation'/('validation.tfrecord-%05d-of-00150'%n)
    with p.open('rb') as f: first=f.read(12)
    print('SHARD',json.dumps(dict(path=str(p),size=p.stat().st_size,header=first.hex())))
PY
