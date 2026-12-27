nvidia-smi --query-gpu=uuid,memory.free --format=csv,noheader,nounits
set -eu
date -Is
cd /mnt/disk1/thsxw/cl1134_wf_xhost
test "$(pwd -P)" = /mnt/disk1/thsxw/cl1134_wf_xhost
nice -n 19 python3 -IBS - <<'PY'
import subprocess,os
from pathlib import Path
out=subprocess.check_output(['ps','-ww','-u',str(os.getuid()),'-o','pid=,ppid=,etime=,time=,stat=,args='],universal_newlines=True)
for line in out.splitlines():
 f=line.split(None,5)
 if len(f)<6:continue
 cmd=f[5]
 if 'start60.py reviewed-start subset' in cmd:print(f[:5],'approved starter')
 elif 'import compare60 as c;' in cmd and 'c.model(r,True)' in cmd:print(f[:5],'cpu load',cmd.split()[-1])
 elif 'compare60.py reviewed-child ' in cmd:print(f[:5],'forward',cmd.split('reviewed-child ')[1][:10])
d=Path('comparison60')
print('comparison60 directory',d.is_dir() and not d.is_symlink())
if d.is_dir() and not d.is_symlink():
 for s in ('20261006','20261007','20261008'):
  print(s,'A saved',sum((d/('A_'+s+'_'+str(i)+'.npz.sha')).is_file() for i in range(31)),'statistics',[(p,(d/(p+'_'+s+'.json')).is_file()) for p in ('A','B')])
PY
date -Is
