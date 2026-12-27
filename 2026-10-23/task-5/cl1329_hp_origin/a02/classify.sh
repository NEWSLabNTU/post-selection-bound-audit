set -eu
/usr/bin/python3 -IBS - <<'PY'
import os,stat,socket,re,json
from pathlib import Path
def need(c):
 if not c:raise ValueError('hold')
uid=1000090
need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==uid)
home=Path('/home/thsxw')
base=home/'cl131/cl1005_multiobj/heldout/pair1303_a02'
r='HP07-a02'
d=home/'KEYAN10_HP07_A02_ORDER29'
for x in (d,base,base/r):
 a=x.lstat()
 need(x.resolve(strict=True)==x and a.st_uid==uid and stat.S_ISDIR(a.st_mode) and stat.S_IMODE(a.st_mode)==0o700)
def exists(p):
 try:a=p.lstat()
 except FileNotFoundError:return False
 need(stat.S_ISREG(a.st_mode) and a.st_uid==uid)
 return True
out=dict(exit_marker=exists(base/(r+'.exit')),outer_exit=exists(d/'outer.exit'),stop=exists(base/r/'stop'),cpu_closed=exists(base/r/'cpu.closed'),pending=exists(base/r/'pending.pc'))
p=base/(r+'.pre_failure')
a=p.lstat()
need(stat.S_ISREG(a.st_mode) and a.st_uid==uid and a.st_nlink==1 and stat.S_IMODE(a.st_mode)==0o400)
out.update(length=a.st_size,classification='not-whitelisted')
if 106<=a.st_size<=128:
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC),'rb') as f:
  need(os.path.samestat(a,os.fstat(f.fileno())))
  b=f.read(a.st_size+1)
  need(len(b)==a.st_size and a.st_ctime_ns==os.fstat(f.fileno()).st_ctime_ns)
 m=re.fullmatch(rb'\["HP07-a02","[0-9a-f]{64}",[0-9]{19},\[([0-9]{1,3}),(null|\["(entry|bridge)",([1-9][0-9]{0,2})\])\]\]\n',b)
 if m:
  i=int(m[1])
  label=next((key for key,lo,hi in [('none',0,0),('receive',50,60),('history',61,65),('mounts',89,126),('born',128,131),('endpoint',132,145),('supervise',224,265)] if lo<=i<=hi),None)
  if label and (m[2]==b'null' or int(m[4])<=(28 if m[3]==b'entry' else 265)):
   out.update(classification=label,line=i,guest=None if m[2]==b'null' else (m[3].decode(),int(m[4])))
print(json.dumps(out,sort_keys=True))
PY
