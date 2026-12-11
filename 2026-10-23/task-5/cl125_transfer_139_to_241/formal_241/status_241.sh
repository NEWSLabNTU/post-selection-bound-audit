#!/usr/bin/env bash
# CL125 formal seed-2 status read on 10.4.42.241 (copied from CL123 formal_139/status_139.sh, 0af66c54..., paths changed). Read-only: no write, no signal, no input to any process.
set -u
export LC_ALL=C
P=/mnt/evo/thsxw/unitraj_av2_v1
DDIR=/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007
WD=/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007
RUN=formal-s20261007-v1
sec() { echo; echo "=== $1"; }
sec "gpu (checked first)"; nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total,utilization.gpu --format=csv < /dev/null 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv < /dev/null 2>&1
sec "host"; hostname < /dev/null; date -Is < /dev/null; uptime < /dev/null
sec "job"; JPID=$(cat "$DDIR/job/job.pid" 2>/dev/null); echo "job_pid=$JPID"
ps -o pid,pgid,sid,etime,stat,cmd -u "$(id -un)" < /dev/null | grep -E 'job_formal_local|train_entry|entry_launcher' | grep -v grep || echo "no job or entry process of this account"
sec "job.out tail"; tail -c 4000 "$DDIR/job/job.out" 2>&1
sec "job.err tail"; tail -c 2000 "$DDIR/job/job.err" 2>&1
sec "terminal"; [ -e "$DDIR/job/terminal.json" ] && cat "$DDIR/job/terminal.json" || echo "terminal.json not present"
sec "entry logs tail"; tail -c 3000 "$DDIR/logs/$RUN.stdout" 2>&1; echo; tail -c 2000 "$DDIR/logs/$RUN.stderr" 2>&1
sec "run tree"; find "$WD/$RUN" -type f -printf '%s %p\n' 2>/dev/null | sort -k2 | tail -40
for f in $(find "$WD/$RUN" -name step_log_rank0.jsonl 2>/dev/null); do echo "step_log=$f lines=$(wc -l < "$f")"; tail -1 "$f" | cut -c1-300; done
for f in $(find "$WD/$RUN" -name RUN_LINEAGE.jsonl 2>/dev/null); do echo "lineage=$f lines=$(wc -l < "$f")"; sha256sum "$f"; done
sec "df"; df -B1 /home/thsxw /mnt/evo < /dev/null
sec "end"
