from pathlib import Path
import base64,json,zlib,hashlib
D=Path(__file__).parent
def create(name,folder,phase):
    C=D/"code"
    raw=(C/"FILES.json").read_bytes()
    sha=hashlib.sha256(raw).hexdigest()
    data=json.dumps({k:base64.b64encode((C/k).read_bytes()).decode() for k in list(json.loads(raw))+["FILES.json"]}).encode()
    env="""set -euo pipefail
umask 077
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
d=/home/thsxw/cl1330_ndp_s5
"""
    if phase==1: env+="mkdir -m 700 \"$d\"\n"
    env+="""
cd "$d"
test "$(pwd -P)" = "$d"
test ! -e cal.1.P0.0.0.used
test ! -L cal.1.P0.0.0.used
test ! -e grant.json
"""
    script=env+f"""nice -n 19 ionice -c3 taskset -c 23 "$py" -IBS - <<'PY'
from pathlib import Path
import hashlib,base64,json,zlib
d=Path('{folder}')
d.mkdir(mode=0o700)
o=json.loads(zlib.decompress(base64.b64decode('{base64.b64encode(zlib.compress(data,9)).decode()}')))
a=base64.b64decode(o['FILES.json'])
assert hashlib.sha256(a).hexdigest()=='{sha}'
m=json.loads(a)
assert set(m)==set(o)-{{'FILES.json'}}
for k,v in o.items():
 p=d/k
 assert not p.is_absolute() and '..' not in p.parts
 b=base64.b64decode(v)
 assert k=='FILES.json' or hashlib.sha256(b).hexdigest()==m[k]
 p.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
 p.chmod(0o400)
 assert p.read_bytes()==b
print('checked',len(m),hashlib.sha256(a).hexdigest())
PY
set -C
nice -n 19 ionice -c3 taskset -c 23 "$py" -IB -u {folder}/host5.py probe {sha} </dev/null >probe{phase}.jsonl || {{ cat probe{phase}.jsonl; exit 1; }}
cat probe{phase}.jsonl
test ! -e cal.1.P0.0.0.used
"""
    (D/name).write_bytes(script.encode())
    print(sha,len(script))
if __name__=="__main__":create("probe.sh","code",1)
