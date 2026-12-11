set -u
# CL829 WOMD: read-only readback after the night poll (night_watch_20261207) found that seed 06 stopped again (attempt
# a0012, driver 1438817, child 1438838, work root fr12). Purpose: exit records, failure type, last complete checkpoint
# and its NAS archive, so that a0013 can resume from it. No writes, no signals, nothing restarted.
# Adapted from probe_a0011_exit_readback.sh (paths, pids and end marker only).
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
uptime
free -m
df -B1 /home/thsxw/mtr_formal_241
W=/home/thsxw/mtr_formal_241/fr12
echo "== fr12 listing"; ls -la --time-style=full-iso "$W"
echo "== serial_exit"; cat "$W/serial_exit.json" 2>/dev/null; echo
echo "== s20261006 exit"; cat "$W/s20261006/exit.json" 2>/dev/null; echo
echo "== driver and child presence"
for p in 1438817 1438838; do if [ -d /proc/$p ]; then echo "$p present $(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-200)"; else echo "$p absent"; fi; done
echo "== s20261006 stdout"; cat "$W/s20261006/stdout.txt"
echo "== s20261006 stderr (last 120 lines)"; tail -120 "$W/s20261006/stderr.txt"
O=/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0012
echo "== native runs"; ls -la --time-style=full-iso "$O/runs"
for N in "$O"/runs/*; do
  echo "== run dir $N"; ls -la --time-style=full-iso "$N"
  echo "== run_events kinds"; grep -o '"kind": *"[a-z_]*"' "$N/run_events.jsonl" | sort | uniq -c
  echo "== run_failed"; grep '"run_failed"' "$N/run_events.jsonl" | cut -c1-3000
  echo "== nas_archive_complete"; grep '"nas_archive_complete"' "$N/run_events.jsonl" | cut -c1-1500
  echo "== run_events (last 12)"; tail -12 "$N/run_events.jsonl" | cut -c1-700
  echo "== run_end_record"; head -c 6000 "$N/run_end_record.json" 2>/dev/null; echo
  echo "== step_log (last 3)"; tail -3 "$N/step_log_rank0.jsonl" | cut -c1-500
  echo "== timing (last 6)"; tail -6 "$N/timing_rank0.jsonl" | cut -c1-500
done
echo "== lineage (last 3)"; tail -3 "$O/RUN_LINEAGE.jsonl" | cut -c1-2500
echo "== checkpoints"; ls -la --time-style=full-iso "$O/checkpoints" | tail -12
echo "== this task's processes"
ps -o pid,etime,rss,args -u thsxw | grep -E 'womd_throughput|verify_throughput|build_womd|run_three_seeds|entry_launcher' | grep -v grep
echo PROBE_A0012_END
