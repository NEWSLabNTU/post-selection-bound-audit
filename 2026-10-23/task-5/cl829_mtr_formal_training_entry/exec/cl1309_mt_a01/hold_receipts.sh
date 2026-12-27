set -euo pipefail
umask 077
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
date -Is
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=/home/thsxw/mtr_formal_241/mt_cl1308_a01
test "$(readlink -f "$D")" = "$D"
"$PY" -IB - <<'PYEND'
from pathlib import Path
import json,stat,hashlib,datetime
root=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a01')
assert (root.stat().st_dev,root.stat().st_ino)==(2065,45501566)
def stamp(t):return datetime.datetime.fromtimestamp(t/1e9).astimezone().isoformat()
for n in ['START','HOLD','EXIT','CLOSED','PARENT']:
    p=root/(n+'.json')
    if not p.exists():
        print(n,'absent')
        continue
    st=p.lstat()
    assert stat.S_ISREG(st.st_mode) and st.st_uid==1000090 and st.st_size<8192
    b=p.read_bytes()
    d=hashlib.sha256(b).hexdigest()
    print(n,len(b),stamp(st.st_mtime_ns),d)
    if n=='START':
        start=d
        assert start=='f87cdc95c5df813b2079a1c97efc42bbb73cb9c8c479ecdddd87160a7d3387a6'
    if n=='HOLD':
        rec=json.loads(b)
        assert rec['start']==start
        print('linked_hold',stamp(rec['time_ns']))
print('origin_dir_created',(root/'origin').is_dir())
PYEND
