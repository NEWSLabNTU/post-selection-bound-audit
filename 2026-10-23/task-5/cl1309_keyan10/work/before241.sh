set -euo pipefail
date -Is
hostname
uptime -s
test "$(hostname)" = newslab-server-241
cd /home/thsxw/cl1286_mtr06_gpu0
test "$(pwd -P)" = /home/thsxw/cl1286_mtr06_gpu0
sha256sum run86.sh produce86.py downstream.py sample_HC.json pre84.sh
grep -E '^(F_END |F_VERIFIED |READBACK_PASS formal )' /home/thsxw/cl1284_mtr06_gpu0/run.log
cat /home/thsxw/cl1284_mtr06_gpu0/EXIT.txt
grep -nE '^(ENTER_C|C_PROGRESS|C_END|C_VERIFIED|INTERRUPTED|STOP )' run.log | tail -9 | cut -c1-210
if test -f EXIT.txt; then cat EXIT.txt; else echo NO_EXIT; fi
/usr/bin/python3 -IB - <<'ADMIN'
import os, re, hashlib
names=sorted(os.listdir('commits'))
items=[n for n in names if re.fullmatch('[0-9]{4}\\.json',n)]
prefix=0
for i,v in enumerate(items):
    if v!='%04d.json'%i:
        break
    prefix+=1
print("MARKERS",len(items),"prefix",prefix,"other",len(names)-len(items),"names_sha256",hashlib.sha256(('\n'.join(items)+'\n').encode()).hexdigest())
ADMIN
ps -p 3892119 -o pid,comm,etime,stat || :
nvidia-smi -i 0 --query-gpu=uuid,driver_version,memory.free --format=csv
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv
date -Is
