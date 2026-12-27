# Rehearsal stand-in for launch08_05.sh (CL1017-16 section 4): no GPU, no ledger, nothing detached.
# Usage: bash standin_launch08.sh <runtime dir> <count file>
# Creates <runtime dir> once (fails if it exists), appends one line to <count file>, writes and prints a launch JSON whose
# corun.own_or_unknown lists this account's (and unreadable-owner) compute processes on the card, read as launch08_05.sh
# does (nvidia-smi query and /proc owner). Sends no signal.
python3 -B - "$@" <<'PY'
import datetime, json, os, subprocess, sys
from pathlib import Path
r, count = Path(sys.argv[1]), Path(sys.argv[2])
r.mkdir(exist_ok=False)
apps = subprocess.run(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,process_name,used_memory', '--format=csv,noheader'],
                      capture_output=True, text=True, check=True).stdout.strip()
own = []
for line in filter(None, apps.splitlines()):
    a_uuid, a_pid, a_name, a_mem = [x.strip() for x in line.split(',')]
    try:
        uid = os.stat('/proc/%s' % a_pid).st_uid
    except FileNotFoundError:
        uid = None
    if uid is None or uid == os.getuid():
        own.append(dict(pid=int(a_pid), uid=uid, name=a_name, mem=a_mem))
t = datetime.datetime.now().astimezone().isoformat()
with count.open('a') as f:
    f.write(t + ' standin launched\n')
ident = dict(time=t, pid=os.getpid(), standin=True, corun=dict(own_or_unknown=own))
(r / 'launch.json').write_text(json.dumps(ident))
print(json.dumps(ident), flush=True)
PY
