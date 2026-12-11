set -u
# CL829 WOMD: read-only readback after attempt a0015 (driver 3882475, work root fr15) exited with code 1 at
# 2026-12-07 13:14:56 +0800, about eight minutes after submission (#6242). Written 13:15 +0800 (sed copy of the a0014 probe). Purpose: the child's error,
# admission and GPU state, and whether a0015 wrote any step or checkpoint. No writes, no signals, nothing restarted.
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
uptime
W=/home/thsxw/mtr_formal_241/fr15
echo "== fr15 listing"; ls -la --time-style=full-iso "$W"
echo "== fr15/s20261006 listing"; ls -la --time-style=full-iso "$W/s20261006"
echo "== serial_exit"; cat "$W/serial_exit.json" 2>/dev/null; echo
echo "== serial_launch"; cat "$W/serial_launch.json" 2>/dev/null | cut -c1-1500; echo
echo "== admission"; cat "$W/s20261006/admission.json" 2>/dev/null; echo
echo "== launch"; cat "$W/s20261006/launch.json" 2>/dev/null; echo
echo "== s20261006 exit"; cat "$W/s20261006/exit.json" 2>/dev/null; echo
echo "== driver presence"; if [ -d /proc/3882475 ]; then echo "3882475 present"; else echo "3882475 absent"; fi
echo "== s20261006 stdout (last 30)"; tail -30 "$W/s20261006/stdout.txt" | cut -c1-400
echo "== s20261006 stderr (last 150)"; tail -150 "$W/s20261006/stderr.txt" | cut -c1-600
O=/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0015
echo "== output root"; ls -la --time-style=full-iso "$O" 2>&1
echo "== native runs"; ls -la --time-style=full-iso "$O/runs" 2>&1
for N in "$O"/runs/*; do
  [ -d "$N" ] || continue
  echo "== run dir $N"; ls -la --time-style=full-iso "$N"
  echo "== run_events kinds"; grep -o '"kind": *"[a-z_]*"' "$N/run_events.jsonl" | sort | uniq -c
  echo "== run_failed"; grep '"run_failed"' "$N/run_events.jsonl" | cut -c1-3000
  echo "== run_events (last 15)"; tail -15 "$N/run_events.jsonl" | cut -c1-900
  echo "== step_log (last 3)"; tail -3 "$N/step_log_rank0.jsonl" 2>/dev/null | cut -c1-500
done
echo "== lineage"; cut -c1-1500 "$O/RUN_LINEAGE.jsonl" 2>&1 | tail -5
echo "== checkpoints"; ls -la --time-style=full-iso "$O/checkpoints" 2>&1 | tail -8
echo PROBE_A0015_END
