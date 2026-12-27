"""CL1311 L21. Administrative target volumes and unused path only."""
from contact08 import deliver
cmd="""set -eu
date -Is
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
/usr/bin/python3 -IBS - <<'PY'
import os,ctypes,errno,subprocess,shutil,stat
from pathlib import Path
def cmd(*args):return subprocess.check_output(args,text=True).strip()
assert os.getuid()==os.geteuid()==1000090
for root,device,rot in [('/var/tmp','/dev/nvme0n1p2','0'),('/home/thsxw','/dev/sda1','1'),('/mnt/wd/thsxw','/dev/sdb1','1')]:
 p=Path(root)
 assert p.resolve(strict=True)==p and p.is_dir() and os.access(p,os.W_OK|os.X_OK)
 st=p.stat()
 print(root,st.st_uid,oct(stat.S_IMODE(st.st_mode)),st.st_dev)
 assert not os.path.lexists(p/'MT139-CL1311-08-a01')
 if root=='/mnt/wd/thsxw':
  assert st.st_uid==os.getuid() and not st.st_mode&0o022
  assert p.parent.stat().st_uid==0 and p.parent.stat().st_mode&stat.S_ISVTX
 dev,fs,opts=cmd('findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',root).split()
 print(dev,fs,opts)
 assert dev==device and fs=='ext4' and 'quota' not in opts and 'rw' in opts.split(',')
 assert cmd('lsblk','-no','ROTA',dev)==rot
 lib=ctypes.CDLL(None,use_errno=True)
 for kind,who in enumerate((os.getuid(),os.getgid())):
  rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.create_string_buffer(256))
  e=ctypes.get_errno()
  print('Q_GETQUOTA',kind,rc,e)
  assert rc==-1 and e==errno.ESRCH
 print('usable',shutil.disk_usage(p).free,'ifree',os.statvfs(p).f_favail)
PY
date -Is
"""
deliver('wd139',cmd)
