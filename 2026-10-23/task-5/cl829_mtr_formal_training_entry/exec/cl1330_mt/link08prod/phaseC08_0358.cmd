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
for n in ('HOLD','COMMON_STOP','EXIT'):
 if os.path.lexists(n):
  print(n,sha(n),read(n) if n=='EXIT' else '')
  if n!='EXIT' or read(n)!=0:raise SystemExit(1)
for role,area in [('formal','hot'),('certificate','cold')]:
 for phase in ('produce','original_readback'):
  name=role+'_'+phase
  if (p/(name+'.pid')).exists():
   pid=read(name+'.pid')
   print(name,pid,live(pid))
  if (p/(name+'.exit')).exists():
   e=read(name+'.exit')
   print('EXIT_STAGE',e)
   assert e['rc']==0 and e['stage']==name and e['pid']==read(name+'.pid')
 if (p/(role+'.json')).exists():
  rec=read(role+'.json')
  assert rec['counts']==[5858,3150786] and len(rec['pins'])==4
  assert [e['rc'] for e in rec['stages']]==[0,0]
  for e in rec['stages']:assert all(e[k]==v for k,v in read(e['stage']+'.exit').items())
  print('ARM',role,sha(role+'.json'),rec['counts'],rec['pins'],rec['runtime_end'])
 else:
  folder=Path(s['site']['plan']['paths'][area])/role
  f=folder/'LEDGER.jsonl'
  if f.exists():
   assert f.resolve(strict=True)==f and f.is_file() and f.stat().st_uid==os.getuid()
   with f.open('rb') as journal:
    counts=[json.loads(line)['n_actions'] for line in journal if line.endswith(b'\n')]
   print('COUNT',role,len(counts),sum(counts))
PY
date -Is
