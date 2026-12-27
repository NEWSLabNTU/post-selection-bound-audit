#!/usr/bin/env bash
# CL1020-30 step 1 (read-only, 241): GPU processes, the Wayformer nuPlan fit's run folder, disk, memory, P5 cache presence.
nvidia-smi
date -Is
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
nvidia-smi --query-gpu=index,uuid,name,driver_version,memory.used,memory.total --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do
  echo "PID $p $(stat -c %U /proc/$p 2>/dev/null) $(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | cut -c1-500)"
done
F=/home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01
ls -la "$F"
test -e "$F/EXIT.json" && { echo EXIT_PRESENT; cat "$F/EXIT.json"; } || echo EXIT_ABSENT
test -e "$F/stdout.ts.log" && { wc -l "$F/stdout.ts.log"; tail -n 6 "$F/stdout.ts.log" | cut -c1-400; }
tmux ls
df -B1 /home /mnt/evo /tmp
grep -E "MemTotal|MemAvailable" /proc/meminfo
echo "== P5 output"
ls -la /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014 /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014/out
command -v tmux setsid
date -Is
