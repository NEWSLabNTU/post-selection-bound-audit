# research 11, 2026-12-22: copy of the MTR executor's read-only phase C status command (link08prod/phaseC08_1500.cmd), run through my own 139 link.
set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
cd /home/thsxw/MT139-CL1311-07-a01.CL1330_08
test "$(pwd -P)" = /home/thsxw/MT139-CL1311-07-a01.CL1330_08
date -Is
cd /home/thsxw/MT139-CL1311-08-a01
test "$(pwd -P)" = /home/thsxw/MT139-CL1311-08-a01
/usr/bin/python3 -IBS - <<'PY'
from pathlib import Path
import json,os,time,hashlib
p=Path.cwd()
def raw(n):
 f=p/n
 assert f.resolve(strict=True)==f and f.is_file() and f.stat().st_uid==os.getuid() and f.stat().st_size<1048576
 return f.read_bytes()
def sha(n):return hashlib.sha256(raw(n)).hexdigest()
def read(n):return json.loads(raw(n))
def live(pid):return (Path('/proc')/str(pid)).is_dir()
assert sha('START.json')=='4dbec96c9242c625f652c0002c60dd5d6c5bc5b371f27e04dbaccc48c1f24f27'
assert sha('release.json')=='1f340a2439735e9e20aeab8c2b31e211f93349a957fd9cdefda49bf7892d4699'
s=read('START.json')
assert s['parent']==read('PARENT')==4021607 and s['run']==p.name
print('TIME',time.time_ns(),'PARENT',s['parent'],live(s['parent']))
for n in ('HOLD','COMMON_STOP'):
 if os.path.lexists(n):
  print(n,'PRESENT')
  raise SystemExit(1)
role,area='certificate','cold'
name=role+'_produce'
if (p/(name+'.pid')).exists():
 pid=read(name+'.pid')
 print(name,pid,live(pid))
 if pid==3217429 and live(pid) and live(s['parent']):
  folder=Path(s['site']['plan']['paths'][area])/role
  f=folder/'LEDGER.jsonl'
  if f.exists():
   assert f.resolve(strict=True)==f and f.is_file() and f.stat().st_uid==os.getuid()
   with f.open('rb') as journal:
    counts=[json.loads(line)['n_actions'] for line in journal if line.endswith(b'\n')]
   print('COUNT',role,len(counts),sum(counts))
PY
date -Is
