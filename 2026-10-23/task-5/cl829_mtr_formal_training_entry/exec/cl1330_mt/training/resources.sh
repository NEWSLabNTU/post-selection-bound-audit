set -eu
date -Is
cd /home/thsxw/MT_CL1330_06
test "$(pwd -P)" = /home/thsxw/MT_CL1330_06
for f in receipt errors EXIT ../cl1286_mtr06_gpu0.CL1330/START ../cl1286_mtr06_gpu0.CL1330/HOLD ../cl1286_mtr06_gpu0.CL1330/CAUSE;do
if test -f "$f" && test ! -L "$f";then stat -c '%n %s %y' "$f"; case "$f" in errors) ;; *) sha256sum "$f";; esac;case "$f" in receipt|EXIT|*/HOLD) head -c 250 "$f";;esac;else echo "$f absent";fi
done
if tmux has-session -t '=MT_CL1330_06' 2>/dev/null;then tmux list-panes -t '=MT_CL1330_06' -F '#{pane_pid} #{pane_dead}';fi
date -Is

set -eu
date -Is
test "$(hostname)" = newslab-server-241
test "$(id -un)" = thsxw
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
cd mtr_formal_241/mt_cl1308_a02
test "$(pwd -P)" = /home/thsxw/mtr_formal_241/mt_cl1308_a02
for f in START.json CLOSED.json PARENT.json EXIT.json release.json code/PACKAGE.tsv;do stat -c '%n %a %u %h' "$f";sha256sum "$f";done
for f in downstream TRAINING_HOLD 20261006_predict 20261006_predict.grant.json 20261006.GPU0.priority.json;do if test -L "$f" || test -e "$f";then echo "present $f";else echo "absent $f";fi;done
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
