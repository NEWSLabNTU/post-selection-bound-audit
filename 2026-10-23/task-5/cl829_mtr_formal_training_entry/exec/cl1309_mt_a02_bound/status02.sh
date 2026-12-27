set -euo pipefail
umask 077
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
date -Is
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=/home/thsxw/mtr_formal_241/mt_cl1308_a02
test "$(readlink -f "$D")" = "$D"
"$PY" -IB - <<'PYEND'
import os,stat,hashlib,json,datetime,sys
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a02')
def need(b):
    if not b:raise ValueError
def inspect():
    s=root.lstat()
    need((s.st_dev,s.st_ino)==(2065,45501587) and stat.S_ISDIR(s.st_mode))
    names=('PRECHECK','START','EXIT','HOLD','CLOSED','PARENT')
    seen=[n for n in names if (root/(n+'.json')).exists()]
    print('markers',*seen)
    if 'START' in seen:
        p=root/'START.json'
        need(stat.S_ISREG(p.lstat().st_mode) and p.stat().st_size<4096)
        b=p.read_bytes()
        r=json.loads(b)
        need(r['release']=='f00cc746f58cbd00e48259875e5d3d5de84b41ee94346cfa34712dde1996b15c' and r['package']=='28a68fd2cfcbf6855a1fee674bbb5073cf59235edc0b2c0fd13d1ad5e892ce86' and r['run']=='MT-CL1308-a02')
        print('START',hashlib.sha256(b).hexdigest(),datetime.datetime.fromtimestamp(r['time_ns']/1e9).astimezone().isoformat())
    if 'PARENT' in seen:return
    def visit(pid,level):
        p=Path('/proc')/str(pid)
        if not p.exists():return
        need(p.stat().st_uid==1000090 and level<=6)
        if level==0:need(b'f00cc746f58cbd00e48259875e5d3d5de84b41ee94346cfa34712dde1996b15c' in (p/'cmdline').read_bytes().split(b'\0'))
        stats=dict(s.split(': ') for s in (p/'io').read_text().splitlines())
        print('level',level,'pid',pid,'rchar',int(stats['rchar']),'read_bytes',int(stats['read_bytes']))
        for c in (p/'task'/str(pid)/'children').read_text().split():visit(int(c),level+1)
    visit(223947,0)
try:inspect()
except BaseException:sys.exit(75)
PYEND
