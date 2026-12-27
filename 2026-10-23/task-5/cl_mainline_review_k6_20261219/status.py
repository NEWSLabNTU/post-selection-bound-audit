"""PC only. Run from T5 with python -I -B. Server operations: approved administrative records and synthetic logs only."""
from pathlib import Path
import subprocess,datetime,hashlib,concurrent.futures
P=Path(__file__).resolve().parent
def stamp():return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds')
def common():
 return r'''date -Is
hostname
nvidia-smi -i 0 --query-gpu=uuid,memory.total,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv,noheader
for pid in $(nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader); do
  ps -o uid=,pid=,ppid=,stat=,etimes=,comm= -p "$pid"
done
echo our_uid=$(id -u)
grep -E '^MemAvailable:|^MemTotal:' /proc/meminfo
df -B1 /home/thsxw
'''
def cmds(n):
 if n=='241':
    return common()+r'''set -eu
for w in /home/thsxw/cl1284_mtr06_gpu0 /home/thsxw/cl1286_mtr06_gpu0; do
 cd "$w"
 test "$w" = "$(pwd -P)"
 echo "$w"
 for f in EXIT.txt run.log; do if test -f "$f" && test ! -L "$f"; then
    if test "$f" = EXIT.txt; then cat "$f"; sha256sum "$f"; else
       grep -E '^(EXIT |F_VERIFIED|C_VERIFIED|C_END |READBACK_PASS |FULL_COMPARISON |F_END )' "$f" | tail -9 | cut -c1-2400
    fi
 else echo "$f missing"; fi; done
done
sha256sum before_shared_cl1310/run86_share.sh produce86.py
cd /home/thsxw/cl131/cl1005_multiobj/heldout
test "$(pwd -P)" = /home/thsxw/cl131/cl1005_multiobj/heldout
for f in HP07-a01.code HP07-a01.coord HP07-a01.slot24 pair1303/HP07-a01; do if test -e "$f" || test -L "$f"; then echo "$f present"; else echo "$f absent";fi;done
date -Is
'''
 if n=='139':
    return common()+r'''set -eu
cd /home/thsxw/MT139-CL1311-07-a01
test "$(pwd -P)" = /home/thsxw/MT139-CL1311-07-a01
for f in HOLD COMMON_STOP EXIT certificate_produce.exit; do if test -f "$f"; then echo "$f present"; else echo "$f absent";fi;done
if test -f cold/certificate/LEDGER.jsonl && test "$(realpath cold/certificate/LEDGER.jsonl)" = "$PWD/cold/certificate/LEDGER.jsonl"; then LC_ALL=C awk -F '"n_actions"[[:space:]]*:[[:space:]]*' 'NF==2 && $2 ~ /^[0-9]+[,}]/ && /}[[:space:]]*$/ {w++; a+=$2} END {print "C_COUNT", w, a, "other", NR-w}' cold/certificate/LEDGER.jsonl;fi
date +%s%N
date -Is
'''
 return r'''set -eu
date -Is
cd /home/thsxw/k11_k6sim
test "$(pwd -P)" = /home/thsxw/k11_k6sim && test ! -L runs
sha256sum k6groups_03.py
for name in eq_A_01 eq_B_01 eq_E_01 eq3_A_01 eq3_B_01 eq3_E_01 eq4_E_01 eq4_A_01; do
 f="runs/$name.jsonl"
 if test -f "$f" && test ! -L "$f"; then
  echo "SERIES $name"
  grep -E '"event": "(group|groups_done|diagnosis|diagnosis_error|end)"' "$f" || :
  if test -f "runs/$name.term" && test ! -L "runs/$name.term"; then grep -E '^EXIT ' "runs/$name.term" || :;fi
 fi
done
date -Is
'''
def snapshot(n):
 if n=='118':
    import importlib.util
    t=importlib.util.spec_from_file_location('t',Path('cl820_labdrive_loader/exec/transport.py'))
    m=importlib.util.module_from_spec(t);t.loader.exec_module(m)
    cmd=m.ssh(n,['bash','--noprofile','--norc','-s'])
 else:
    cmd=['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-o','ConnectTimeout=9','-o','ServerAliveInterval=15','thsxw@10.4.42.'+n,'bash --noprofile --norc -s']
 req=cmds(n)
 dest=P/('live'+n+'.txt')
 with dest.open('x',encoding='utf8',newline='\n') as f:
    f.write(stamp()+' read-only '+n+'\n'+req+'---\n')
    r=subprocess.run(cmd,input=req.encode(),capture_output=True,timeout=42)
    content=(r.stdout+b'\n'+r.stderr).decode('utf8',errors='replace')
    f.write(content+'\n'+stamp()+' rc='+str(r.returncode)+'\n')
 print(n,r.returncode,hashlib.sha256(dest.read_bytes()).hexdigest())
 if n=='118':
    print('\n'.join(x[:300] for x in content.splitlines() if '"event": "group"' not in x))
 else:print(content[:3024])
with concurrent.futures.ThreadPoolExecutor(3) as ex:list(ex.map(snapshot,['241','139','118']))
