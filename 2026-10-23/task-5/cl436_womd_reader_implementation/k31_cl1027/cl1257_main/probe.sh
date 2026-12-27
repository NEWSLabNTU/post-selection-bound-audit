nvidia-smi --query-gpu=index --format=csv,noheader
set -euo pipefail
umask 077
date -Is
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
d=/home/thsxw/womd_recv_v1/reader_check/cl1257_main
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
base=/home/thsxw/womd_recv_v1
hist=/mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl
df -B1 "$base"
test "$(realpath -m "$d")" = "$d"
test ! -e "$d" && echo NEW_ROOT || exit 2
command -v tmux
nice -n 19 ionice -c3 sha256sum "$py"
nice -n 19 ionice -c3 "$py" -IB - <<'PC'
from pathlib import Path
import hashlib,json,numpy as np,sys
print(sys.version,np.__version__)
root=Path('/home/thsxw/womd_recv_v1')
def get(p,pin):
    assert p.resolve(strict=True)==p
    b=p.read_bytes()
    h=hashlib.sha256(b).hexdigest()
    print(p,h,pin)
    assert h==pin
    return json.loads(b)
nd=root/'ndpnet'
m=get(nd/'LANDED_CL1169.json','72656ee18b4c838f659a2503f18e63404c3bb43438dbd284002e74d8d19f83a7')
for i,x in enumerate(m['files']):
    o=get(nd/x['manifest'],x['manifest_sha256'])
    print(list(o))
    for k,v in o.items():
        if isinstance(v,list):print(k,len(v),str(v[:1])[:400] if not i else '')
        elif i==0 or 'sha' in k or 'source' in k:print(k,str(v)[:900])
get(root/'densetnt/LANDED_CL1156.json','10abe84c8837c1d7c967e6b63e3839b195174c85f1b4372cd567b8af2ea38006')
PC
