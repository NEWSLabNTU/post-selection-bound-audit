set -eu
umask 077
ulimit -c 0
cd /home/thsxw
test "$(hostname)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test "$(sha256sum "$PY" | cut -d' ' -f1)" = 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8
C=/home/thsxw/WF9-CL1314-a01.control
E=/home/thsxw/WF9-CL1314-a01.entry
/usr/bin/python3 -IBS - <<'PY'
import base64,hashlib,json,io,zipfile,os
from pathlib import Path
def need(x):
 if not x:raise SystemExit(42)
def save(p,b):
 with p.open('xb') as f:f.write(b);f.flush();os.fsync(f.fileno())
def h(x):return hashlib.sha256(x).hexdigest()
o=Path('WF9-CL1314-a01')
c=Path(str(o)+'.control')
e=Path(str(o)+'.entry')
need(all(not os.path.lexists(p) for p in (o,c,e)))
z=base64.b64decode('@ZIP@',validate=True)
g=base64.b64decode('@GRANT@',validate=True)
need(h(g)=='@GH@' and h(z)==json.loads(g)['zip'])
a=zipfile.ZipFile(io.BytesIO(z))
files=a.read('FILES.json')
need(h(files)==json.loads(g)['files'])
m=json.loads(files)
need(set(a.namelist())==set(m)|{'FILES.json'} and len(a.namelist())==len(m)+1)
c.mkdir(mode=0o700)
save(c/'grant.json',g)
e.mkdir(mode=0o700)
(e/'wf9').mkdir(mode=0o700)
save(e/'FILES.json',files)
for n,d in m.items():
 need(Path(n).parent in (Path('.'),Path('wf9')) and n.endswith('.py') and h(a.read(n))==d)
 save(e/n,a.read(n))
 need(h((e/n).read_bytes())==d)
for name in ('tmp','cache','mpl'):(c/name).mkdir(mode=0o700)
for p in (c,e/'wf9',e,Path('.')):
 fd=os.open(p,os.O_DIRECTORY|os.O_RDONLY);os.fsync(fd);os.close(fd)
PY
cd "$C"
rc=0
env -i HOME=/home/thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 CUDA_VISIBLE_DEVICES='' PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 TMPDIR="$C/tmp" MPLCONFIGDIR="$C/mpl" XDG_CACHE_HOME="$C/cache" PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet nice -n 19 ionice -c3 "$PY" -B -s "$E/main.py" outer '@GH@' </dev/null >/dev/null 2>/dev/null || rc=$?
printf 'OUTER %s\n' "$rc" > shell_wait.txt
printf 'OUTER %s\n' "$rc"
/usr/bin/python3 -IBS - <<'PY'
import json,os
from pathlib import Path
for f in ('raw.json','hold.json','complete.json'):
 if Path(f).is_file():
  r=json.loads(Path(f).read_bytes())
  print(f,json.dumps({k:r[k] for k in ('run','pid','rc','time','reason','count','verified','exceptions','build','start','end','evidence','scoring_reads') if k in r},sort_keys=True))
PY
exit "$rc"
