nvidia-smi -L
set -eu
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
sha256sum trial_input_plan.json trial_segment_r4.sh trial_run_r4.py trial_import_route_r4.py trial_guard_r3.py
printf 'SCORE_SEED_AND_TASK_PROCESSES\n'
timeout 20s /usr/bin/python3 -I -S -B - <<'PY'
import json
import os
from pathlib import Path

task = Path.cwd()
self_pid = os.getpid()
known = {self_pid}
parent = os.getppid()
while parent > 1 and parent not in known:
    known.add(parent)
    fields = (Path('/proc') / str(parent) / 'status').read_text().splitlines()
    parent = int(next(row.split()[1] for row in fields if row.startswith('PPid:')))
run_id = 'formal-s20261008-v1'
status = json.loads(Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json').read_text())['runs'][run_id]
pid = status['pid']
print('WAYFORMER_CLOSEOUT', json.dumps({'run_identity': run_id, 'pid': pid, 'state': status['state'],
      'card': status['card'], 'same_account_live': (Path('/proc') / str(pid)).stat().st_uid == os.getuid()}, sort_keys=True))
own = []
for entry in Path('/proc').iterdir():
    if not entry.name.isdecimal() or int(entry.name) in known:
        continue
    try:
        if entry.stat().st_uid != os.getuid():
            continue
        cwd = (entry / 'cwd').readlink()
        if cwd == task or task in cwd.parents:
            own.append(int(entry.name))
    except (FileNotFoundError, PermissionError, ProcessLookupError):
        continue
print('TASK_WORKLOAD_PROCESSES', json.dumps(sorted(own)))
PY
printf 'FINAL_COMPUTE_PROCESS_READBACK\n'
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader
date -Ins
