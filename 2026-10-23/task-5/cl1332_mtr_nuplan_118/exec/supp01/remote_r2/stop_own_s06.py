"""Stops my own cause run of seed 06 on 118: run.sh (PID 2503556, started 2026-12-24 07:23:31) and its running diag_full_s06.py.  Nothing else.
usage: python -B stop_own_s06.py OWNER_WORDS.txt RECORD_NAME
run118.py refuses the word kill, so this goes through the same pinned transport and is sent only with the owner's written words for exactly this.
On 118 each process must be mine, hold the expected command line and folder, and the second must be a child of the first; otherwise nothing is stopped."""
import datetime
import hashlib
import subprocess
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
T5 = H.parents[3]
sys.path.insert(0, str(T5 / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402

words = Path(sys.argv[1]).read_text(encoding='utf-8')
if '2503556' not in words or not words.strip():
    sys.exit('REFUSED: no written approval naming the run')
BODY = r'''nvidia-smi --query-gpu=index,memory.free,memory.used --format=csv,noheader
R=2503556
F=/home/thsxw/mtr_eval_118_20261212/prod_r1/cause_full_s06
date -Is
[ "$(ps -o user= -p $R)" = thsxw ] && [ "$(ps -o args= -p $R)" = "bash run.sh" ] && [ "$(readlink /proc/$R/cwd)" = $F ] || { echo "REFUSED: run.sh is not the expected process"; exit 1; }
C=$(ps -u thsxw -o pid=,ppid=,args= | awk -v r=$R '$2 == r && /diag_full_s06\.py/{print $1}')
ps -o pid,ppid,lstart,etime,rss,args -p $R${C:+,$C} | cut -c1-140
kill -TERM $R
[ -n "$C" ] && kill -TERM $C
for i in $(seq 1 20); do ps -p $R${C:+,$C} > /dev/null || break; sleep 1; done
echo "left:"; ps -o pid,ppid,etime,rss,args -p $R${C:+,$C} | cut -c1-140
ps -u thsxw -o pid,ppid,etime,rss,args | grep diag_full | grep -v grep | cut -c1-120
free -m | head -n 2; tail -n 3 $F/RUN.log | cut -c1-160; ls -la $F/DIAG64_PART_0*.json; date -Is; echo STOP_DONE
'''
rec = T5 / 'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records' / sys.argv[2]
with rec.open('xb') as f:
    f.write(('PC_START %s\nSCRIPT %s\nSCRIPT_SHA256 %s\nAPPROVAL %s\n--- remote output ---\n' % (datetime.datetime.now().astimezone().isoformat(), Path(__file__).resolve(), hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), sys.argv[1])).encode())
    f.flush()
    rc = subprocess.run(ssh('118', ['bash', '--noprofile', '--norc', '-s']), input=BODY.encode(), stdout=f, stderr=subprocess.STDOUT, timeout=90).returncode
    f.write(('\n--- end ---\nSSH_EXIT %s\n' % rc).encode())
print('SSH_EXIT', rc)
