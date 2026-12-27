nvidia-smi --query-gpu=index --format=csv
date -Is
df -PB1 /home/thsxw
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
nice -n 19 python3 -IBS - <<'PY'
import json,hashlib,base64
from pathlib import Path
for i in [6,7,8]:
 p=Path('/home/thsxw/cl812_s0%d_rehearsal_01/ledgers/formal/HEADER.json'%i)
 assert p.resolve()==p
 b=p.read_bytes()
 print('HEADER',i,hashlib.sha256(b).hexdigest(),base64.b64encode(b).decode())
 for k,v in json.loads(b).items():
  print(i,k,repr(list(v)[:40] if type(v)==dict else v)[:300])
 for k,v in json.loads(b)['model'].items():
  print('model',i,k,repr(list(v)[:30] if type(v)==dict else v)[:200])
p=Path('/home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015')
for d in ['wfledger','inputs','inputs_fit']:
 print(d,[x.name for x in (p/d).iterdir() if not any(s in x.name.lower() for s in ('label','score','truth','held','seal'))][:25])
PY
date -Is
