nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec nice -n 19 bash --noprofile --norc -s <<'CL1169_SCRIPT'
set -eu
date -Is
cd /home/thsxw/womd_recv_v1/ndpnet
test ! -e LANDED_CL1169.json
test "$(tail -1 .cl1169/assembly.log)" = READY_TO_SEAL
echo 'Expected six verified reports and zero premature LANDED, require at least 460000000000 B'
python3 -I -B - <<'PY'
import json,os,hashlib,shutil
from pathlib import Path
work=Path('.cl1169')
raw=(work/'VERIFIED.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='baf775430d56601a7f7775eae45d6794b700f1a5acb6dc87d657312d2db733e5'
spec=json.loads(raw)
assert len(spec)==3
for item in spec:
    for field,digest,n in [('file','sha256','bytes'),('manifest','manifest_sha256','manifest_bytes')]:
        name=item[field]
        receipt=json.loads((work/(name+'.ok.json')).read_bytes())
        print(name,receipt['observed'],item[digest],Path(name).stat().st_size,item[n])
        assert receipt['observed']==receipt['expected']==item[digest] and receipt['bytes']==Path(name).stat().st_size==item[n]
free=shutil.disk_usage('.').free
print('FREE_241',free)
assert free>=460000000000
with (work/'all_verified.ok').open('xb') as out:out.write(b'PASS\n')
PY
date -Is
CL1169_SCRIPT
