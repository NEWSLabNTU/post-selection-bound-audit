set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
cd /home/thsxw/MT139-CL1311-07-a01.CL1330_08
test "$(pwd -P)" = /home/thsxw/MT139-CL1311-07-a01.CL1330_08
date -Is
date -Is
/usr/bin/python3 -IBS - <<'PY'
from pathlib import Path
import os,hashlib,json,stat
b=Path.cwd()
r=b/'reserved'
j=b/'journal'
a=Path('/home/thsxw/MT139-CL1311-08-a01')
for d,names in [(b,'parent.exit parent.errors HOLD COMMON_STOP clearance.json'),(r,'received approval.pins issue08.once HOLD COMMON_STOP'),(j,'grant.request release08.json issue08.status HOLD DEFERRED COMMON_STOP'),(a,'release.json START.json PARENT formal_produce.pid formal_produce.exit HOLD COMMON_STOP EXIT')]:
 for n in names.split():
  p=d/n
  if not os.path.lexists(p):continue
  assert p.resolve(strict=True)==p and p.is_file() and p.stat().st_uid==os.getuid()
  if n=='parent.errors':print(n,p.stat().st_size);continue
  assert p.stat().st_size<1048576
  raw=p.read_bytes()
  print(d.name,n,hashlib.sha256(raw).hexdigest())
  if n in ('parent.exit','EXIT','PARENT','formal_produce.pid','HOLD','DEFERRED','issue08.status','formal_produce.exit'):print(n,raw[:300].decode())
  if n=='START.json':
   s=json.loads(raw);print('START',s['parent'],s['time_ns'],s['run'],s['package'],s['site']['gpu']['resource_sha'])
  if n=='formal_produce.pid':
   pid=int(raw);proc=Path('/proc')/str(pid)
   if proc.exists() and proc.stat().st_uid==os.getuid():
    fields=(proc/'stat').read_text().rsplit(')',1)[1].split()
    print('F live',pid,fields[0],fields[1],fields[19])
PY
date -Is
