set -eu
date -Is
test "$(hostname)" = newslab-server-241
test "$(id -un)" = thsxw
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
for d in MT_CL1330_06 cl1286_mtr06_gpu0.CL1330 mtr_formal_241/mt_cl1308_a02/downstream mtr_formal_241/mt_cl1308_a02/20261006_predict mtr_formal_241/mt_cl1308_a02/TRAINING_HOLD;do
if test -L "$d" || test -e "$d";then echo "$d present";else echo "$d absent";fi
done
sha256sum cl1284_mtr06_gpu0/produce84.py cl1284_mtr06_gpu0/run84.sh cl1286_mtr06_gpu0/run86.sh cl1286_mtr06_gpu0/produce86.py cl1286_mtr06_gpu0/downstream.py cl870_mtr_5090_short/venv/pyvenv.cfg cl870_mtr_5090_short/venv/bin/python
for d in cl1284_mtr06_gpu0 cl1286_mtr06_gpu0;do test -f "$d/EXIT.txt" && head -c 70 "$d/EXIT.txt"; done
df -B1 .;df -i .;ulimit -n
if command -v quota >/dev/null; then quota -s || true;else echo QUOTA_UNAVAILABLE;fi
cat /proc/loadavg
/usr/bin/python3 -IBS - <<'PY'
import os,time
from pathlib import Path
a=int(next(z.split()[1] for z in Path('/proc/meminfo').read_text().splitlines() if z.startswith('MemAvailable:')))*1024
root=Path('/sys/fs/cgroup')
sub=next(z[4:] for z in Path('/proc/self/cgroup').read_text().splitlines() if z.startswith('0::/'))
cur=root/sub
assert cur.resolve()==cur and (cur==root or root in cur.parents)
while True:
 for n in ('memory.max','memory.high'):
  if (cur/n).exists() and (cur/n).read_text().strip()!='max':a=min(a,int((cur/n).read_text())-int((cur/'memory.current').read_text()))
 if cur==root:break
 cur=cur.parent
p=Path('/proc/3654495')
boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip()
banks={}
t=-1
try:
 def proc():
  z=(p/'stat').read_bytes().rsplit(b')',1)[1].split()
  assert z[0] not in (b'Z',b'X') and p.stat().st_uid==os.getuid()
  v=int(z[19])
  start=int(next(l.split()[1] for l in Path('/proc/stat').read_text().splitlines() if l.startswith('btime ')))+v/os.sysconf('SC_CLK_TCK')
  assert abs(start-1797732395.1524093)<3
  return v
 t=proc()
 for f in (p/'fd').iterdir():
  if os.readlink(f)!='/memfd:k6-rows (deleted)':continue
  b=f.stat()
  assert b.st_uid==os.getuid() and b.st_size==9686609744 and os.readlink(f)=='/memfd:k6-rows (deleted)'
  banks[b.st_dev,b.st_ino]=min(b.st_blocks*512,b.st_size)
 assert len(banks)==3 and proc()==t
except (OSError,AssertionError):banks={}
print('time',time.time(),'boot',boot,'tick',t,'avail',a,'credit',sum(banks.values()),'net',a+sum(banks.values())-94*2**30)
PY
nvidia-smi -i 0 --query-gpu=uuid,driver_version,memory.free,utilization.gpu --format=csv,noheader
vmstat 1 3
date -Is
