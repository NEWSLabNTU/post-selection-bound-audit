nvidia-smi --query-gpu=uuid,memory.free --format=csv,noheader,nounits
set -eu
date -Is
nice -n 19 python3 -IBS - <<'PY'
import os,subprocess
gpu=subprocess.check_output(['nvidia-smi','--query-compute-apps=pid,used_memory','--format=csv,noheader,nounits'],universal_newlines=True)
mem={s.split(',')[0].strip():s.split(',')[1].strip() for s in gpu.splitlines() if ',' in s}
procs=subprocess.check_output(['ps','-ww','-u',str(os.getuid()),'-o','pid=,ppid=,etime=,time=,stat=,args='],universal_newlines=True)
p={x[0]:x for l in procs.splitlines() if len(x:=l.split(None,5))==6}
print('own GPU PID:MiB',[(pid,m) for pid,m in mem.items() if pid in p])
print('other GPU processes count',sum(pid not in p for pid in mem))
for pid,x in p.items():
 if pid in mem or 'ndpnet' in x[5].lower() or 'start60.py reviewed-start subset' in x[5] or 'compare60.py reviewed-child' in x[5]:
  print('OWN',*x[:5],x[5])
  if pid in mem and x[1] in p and 'ndpnet' in p[x[1]][5].lower():print('PARENT',*p[x[1]])
PY
date -Is
