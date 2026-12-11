nvidia-smi -L
set -eu
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
printf '%s  trial_input_plan.json\n' b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc | sha256sum -c -
printf 'TRIAL_INPUT_PLAN_BEGIN\n'
cat trial_input_plan.json
printf 'TRIAL_INPUT_PLAN_END\n'
if test -f trial_smoke_terminal.txt; then
    printf 'SMOKE_TERMINAL '; cat trial_smoke_terminal.txt
    if grep -q 'rc=0$' trial_smoke_terminal.txt; then
        for f in before.json trial_result.json after.json; do
            printf 'SMOKE_FILE %s\n' "$f"
            cat "trial_smoke/$f"
        done
    else
        printf 'SMOKE_STDERR_TAIL\n'
        tail -n 30 trial_smoke_stderr.log
        printf 'SMOKE_LAUNCH_TAIL\n'
        tail -n 10 trial_smoke_launch.log
    fi
else
    printf 'SMOKE_PENDING pid='; cat trial_smoke_launcher_pid.txt
fi
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader
timeout 20s /usr/bin/python3 -I -S -B - <<'PY'
import json
import os
from pathlib import Path

task = Path.cwd()
self_pid = os.getpid()
ours = []
for proc in Path('/proc').iterdir():
    if not proc.name.isdecimal() or int(proc.name) == self_pid:
        continue
    try:
        if proc.stat().st_uid != os.getuid():
            continue
        cwd = (proc / 'cwd').readlink()
        if cwd == task or task in cwd.parents:
            ours.append(int(proc.name))
    except (FileNotFoundError, PermissionError, ProcessLookupError):
        continue
print('TASK_CWD_PROCESSES_INCLUDING_THIS_READBACK_SHELL', json.dumps(sorted(ours)))
PY
date -Ins
