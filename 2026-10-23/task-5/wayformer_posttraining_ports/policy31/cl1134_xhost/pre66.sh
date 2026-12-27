nvidia-smi --query-gpu=uuid,memory.free --format=csv,noheader,nounits
set -eu
date -Is
cd /mnt/disk1/thsxw/cl1134_wf_xhost
test "$(pwd -P)" = /mnt/disk1/thsxw/cl1134_wf_xhost
for n in compare60.py start60.py loaded51.tsv decision60.json comparison60; do
 if test -e "$n" || test -L "$n"; then echo "PRESENT $n"; else echo "ABSENT $n"; fi
done
nice -n 19 python3 -IBS - <<'PY'
import subprocess,os
table=subprocess.check_output(['ps','-ww','-u',str(os.getuid()),'-o','pid=,args='],universal_newlines=True).strip().splitlines()
assert table and all(l.strip().split()[0].isdigit() for l in table)
matches=[]
for line in table:
 fields=line.strip().split(None,1)
 if fields[0]=='1015678' or (len(fields)>1 and 'ndpnet' in fields[1].lower() and ('s08_20261211' in fields[1] or '20261008' in fields[1])):
  matches.append(fields[0])
print('NDPNet08 matching PIDs',matches)
PY
df -PB1 .
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader
date -Is
