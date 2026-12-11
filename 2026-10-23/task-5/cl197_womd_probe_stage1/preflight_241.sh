nvidia-smi
set -eu
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=''
date -Iseconds
nice -n 19 python3 -B - <<'PY'
import pathlib,hashlib,json,shutil
r=pathlib.Path('/mnt/evo/thsxw/womd_probe')
free=shutil.disk_usage('/mnt/evo').free
print('FREE_BYTES',free)
assert free>=50_000_000_000,'STOP: disk free below 50 GB'
bindings={
str(r/'stage0/windows.jsonl'):'2dc8724f422dad61a50ac636c1284bd5af87d0a072b9047ac8ec8384eaa8f544',
'/home/thsxw/cl131/formal_s20261007/ckpt/epoch=100-b64f61b32ff894cdf.ckpt':'e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645',
'/home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt':'2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381',
}
for name,want in bindings.items():
    p=pathlib.Path(name)
    if not p.is_file():
        print('MISSING_BOUND_FILE',name)
        continue
    h=hashlib.sha256(p.read_bytes()).hexdigest()
    print('BINDING',name,h,h==want)
    assert h==want,'STOP: binding SHA mismatch'
print('STAGE1_EXISTS',(r/'stage1').exists())
if (r/'stage1').exists():
    print('STAGE1_TOPLEVEL',sorted(p.name for p in (r/'stage1').iterdir()))
print('TOOLS')
c=pathlib.Path('/home/thsxw/cl131/formal_s20261008/code')
for name in ['bound_seed2.json','autobot_read_config.json']:
    print(name,(c/name).read_text())
print('CL196_CODE')
p=pathlib.Path('/home/thsxw/cl131/cl196_womd_stage0/window_candidates_stage0_v2.py')
print(str(p),hashlib.sha256(p.read_bytes()).hexdigest())
PY
PYTHONPATH=/home/thsxw/cl131/formal_s20261008/code /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
from cl131.common import tools_sha256
h=tools_sha256()
print('TOOLS_SHA',h)
assert h=='914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26','STOP: tools binding mismatch'
PY
