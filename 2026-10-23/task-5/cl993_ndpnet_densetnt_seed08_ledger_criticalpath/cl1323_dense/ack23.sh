set -eu
date -Is
/usr/bin/python3 -IBS - "$@" <<'PY'
import hashlib,stat,os,pwd,socket,sys,json
from pathlib import Path
def need(ok):
 if not ok:raise RuntimeError('HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):
 s=p.lstat()
 need(p.resolve(strict=True)==p and s.st_uid==1000090 and stat.S_ISREG(s.st_mode) and s.st_nlink==1 and s.st_size<2000000)
 return p.read_bytes()
kit,review=sys.argv[1:]
need(os.getuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw' and socket.gethostname()=='newslab-118-server')
v=Path('/mnt/renegade/thsxw');r=v/'CL1323_dense_07_08';d=r/'evidence'
need(r.resolve()==r and d.resolve()==d and r.stat().st_dev==os.stat('/dev/nvme1n1p1').st_rdev)
k=read(r/'KIT.json')
need(sha(k)==kit)
for name,h in json.loads(k).items():need(sha(read(r/name))==h)
print('KIT verified',kit,'review',review)
def evidence(n):
 b=read(d/n);a=json.loads(b)
 need(a['kit']==kit and a['review']==review)
 print(n,a['at'],sha(b))
 return a
a=evidence('armed')
need(a['owner']=='68e35102bbe03686a1a1f65547908ad7f3c674613713f0a3be27f6d5cc38c3a0')
wait=evidence('waiting07')
need(wait['start']=='edf20edf4677541afbcf1609b6d09fd24039971bb08e606e837e04c4127d945e')
for n in ('terminal07.exit','accepted07','choice','plan.intent','plan.exit','issue.intent','issued','actual08','outer08.exit','accepted08','HOLD'):
 if (d/n).is_file():
  z=evidence(n)
  print('status',n,z.get('rc'),z.get('branch'))
  need(n!='HOLD' and z.get('rc',0)==0)
def live(pid,cmd):
 p=Path('/proc')/str(pid)
 try:return p.stat().st_uid==1000090 and sha((p/'cmdline').read_bytes())==cmd
 except (FileNotFoundError,ProcessLookupError):return False
args=['/home/thsxw/cl820/cl823/venv/bin/python','-I','-B',str(r/'relay23.py'),kit,review]
alive=live(a['pid'],sha(b''.join(os.fsencode(x)+b'\0' for x in args)))
print('controller',a['pid'],'live',alive,'outer rc',read(d/'rc').strip() if (d/'rc').is_file() else None)
need(alive or ((d/'accepted08').is_file() and read(d/'rc')==b'0\n'))
if not (d/'accepted07').exists():
 need(not (d/'choice').exists() and not os.path.lexists(v/'DT-B1-CL1322-08-a01'))
 print('07 outer live',live(**wait['outer']),'08 unissued')
PY
date -Is
