set -eu
date -Is
/usr/bin/python3 -IBS - "$@" <<'PY'
import os,sys,pwd,socket,json,hashlib,stat,re
from pathlib import Path
def need(q):
 if not q:raise RuntimeError('HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):
 a=p.lstat()
 need(p.resolve()==p and a.st_uid==os.getuid() and stat.S_ISREG(a.st_mode) and a.st_nlink==1 and a.st_size<1048576)
 return p.read_bytes()
def get(p):return json.loads(read(p))
def live(s):
 p=Path('/proc')/str(s['pid'])
 return p.exists() and p.stat().st_uid==os.getuid() and sha((p/'cmdline').read_bytes())==s['cmd']
tag,mh,th,cmd=sys.argv[1:]
need(socket.gethostname()=='newslab-118-server' and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
need(tag in ('DT-B1-CL1322-07-a01','DT-B1-CL1322-08-a01'))
root=Path('/mnt/renegade/thsxw')/tag
issue=root/'issue';a=root/'all'
print('ID',tag,'expected outer cmd',cmd,'issue_cmd',read(issue/'cmd').split()[0].decode() if (issue/'cmd').exists() else None)
for p in (issue/'rc',a/'STOP',a/'YIELD',a/'complete'):
 print(p.name,'expected absent while running','present',p.exists(),read(p).strip() if p.name=='rc' and p.exists() else '')
if (a/'start').is_file():
 start=get(a/'start')
 print('start',start['at'],'expect True',start['ticket']==th and start['manifest']==mh and start['outer']==cmd,'live',live(start),'sha',sha(read(a/'start')))
 s=20261007 if '07-' in tag else 20261008
 expect={20261007:'f4b34e5caadeddbb6c8a7d093cc36bca2c13df01e9ab4a09f5cd0b8ad70eb5de',20261008:'b25676453264236af4e97c01add368e068bea73404ef29d6f3653271b0d9de9f'}[s]
 for j in (0,1,2):
  w=a/(str(s)+'.'+str(j))
  print(j,'initial spawn expected',j<2,'observed',(w/'spawn').exists())
  if not (w/'spawn').exists():continue
  sp=get(w/'spawn')
  print('live',live(sp),'parent and binding expect True',sp['parent']==start['pid'] and sp['ticket']==th and sp['manifest']==mh,'entered',(w/'entered').exists() and get(w/'entered')['meta']==sp)
  if (w/'actual').exists():
   v=get(w/'actual')
   print('build expected',expect,'observed',sha(json.dumps(v['build'],sort_keys=True,separators=(',',':')).encode()),'expected calls 0 observed',v['calls'])
  if (w/'exit').exists():print('early exit expected absent observed',get(w/'exit')['rc'])
PY
date -Is
