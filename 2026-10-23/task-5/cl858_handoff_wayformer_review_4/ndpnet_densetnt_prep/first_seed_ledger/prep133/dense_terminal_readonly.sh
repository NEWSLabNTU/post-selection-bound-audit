set -eu
date -Is
python3 -B - <<'PY'
from pathlib import Path
import json,hashlib,datetime
r=Path('/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007')
p=r/'formal_20261006/last.pt'; c=r/'formal_20261006.complete.json'; receipt=json.loads(c.read_text());h=hashlib.sha256(p.read_bytes()).hexdigest()
assert h==receipt['checkpoint_sha256'] and p.stat().st_size==receipt['bytes'] and receipt['exit_code']==0 and receipt['epoch']==30 and receipt['adam_max_step']==727320
print(json.dumps(dict(path=str(p),bytes=p.stat().st_size,sha256=h,completion_time=datetime.datetime.fromtimestamp(c.stat().st_mtime).astimezone().isoformat(),receipt=receipt,allocated_GiB=receipt['allocated']/2**30,reserved_GiB=receipt['reserved']/2**30)))
PY
