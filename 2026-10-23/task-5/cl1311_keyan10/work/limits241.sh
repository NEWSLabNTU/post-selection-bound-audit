set -eu
date -Is
hostname; id -u
findmnt -n -T /home/thsxw -o SOURCE,FSTYPE,OPTIONS
findmnt -n -T /mnt/evo/thsxw -o SOURCE,FSTYPE,OPTIONS
command -v bwrap && bwrap --version || :
command -v tmux
sha256sum /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ulimit -a
grep -E '^(NoNewPrivs|Seccomp|Cpus_allowed_list)' /proc/self/status
cat /proc/self/cgroup
/usr/bin/python3 -IBS - <<'PY'
import os,ctypes,errno,subprocess,pathlib
lib=ctypes.CDLL(None,use_errno=True)
for path in ['/home/thsxw','/mnt/evo/thsxw']:
 dev=subprocess.check_output(['findmnt','-n','-T',path,'-o','SOURCE']).strip()
 for k,i in enumerate([os.getuid(),os.getgid()]):
  buf=ctypes.create_string_buffer(256)
  rc=lib.quotactl((0x800007<<8)|k,dev,i,buf)
  print('quota',dev,k,rc,errno.errorcode.get(ctypes.get_errno()) if rc else 'active')
for line in pathlib.Path('/proc/self/cgroup').read_text().splitlines():
 n,key,where=line.split(':',2)
 if n=='0':base=pathlib.Path('/sys/fs/cgroup');files=['memory.max','memory.current','memory.high']
 elif 'memory' in key.split(','):base=pathlib.Path('/sys/fs/cgroup/memory');files=['memory.limit_in_bytes','memory.usage_in_bytes']
 else:continue
 here=base/where.lstrip('/')
 while here.is_relative_to(base):
  for f in files:
   p=here/f
   if p.is_file():print(p,p.read_text().strip())
  if here==base:break
  here=here.parent
PY
free -b
nvidia-smi -i 0 --query-gpu=uuid,driver_version,memory.free,utilization.gpu --format=csv
date -Is
