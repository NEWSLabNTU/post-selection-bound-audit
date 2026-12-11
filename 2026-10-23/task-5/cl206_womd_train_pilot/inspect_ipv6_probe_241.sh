nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
python3 -B - <<'PY'
import pathlib,json,hashlib
f=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/urllib3/util/connection.py')
lines=f.read_text().splitlines()
for i,l in enumerate(lines):
    if 'def _has_ipv6' in l:
        print('IPV6_PROBE_SOURCE',json.dumps(dict(path=str(f),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),lines=[dict(line=j+1,text=lines[j]) for j in range(i,min(len(lines),i+40))]),ensure_ascii=True))
PY
