set -u
# CL829 WOMD: read-only readback after the seed-06 attempt a0010 exited with code 1 (fr10/s20261006/exit.json
# 13:03:18Z; serial_exit.json 'Preserve failed seed without automatic restart'), seen in status #6149. Purpose: the
# recorded cause and timing, and whether this task's CPU dry checks (started 20:59:15 +08) could have contributed
# (memory, kernel OOM, load). No writes, no signals, nothing restarted.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
date -Iseconds
uptime
free -m
nproc
F=/home/thsxw/mtr_formal_241/fr10/s20261006
echo "== fr10 s20261006 stdout"; cat "$F/stdout.txt"
echo "== fr10 s20261006 stderr (last 120 lines)"; tail -120 "$F/stderr.txt"
N=/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0010/runs/fc79b2810bd847e5b340f110d45e07b6
echo "== native run dir"; ls -la --time-style=full-iso "$N"
echo "== run_events (last 20)"; tail -20 "$N/run_events.jsonl" | cut -c1-700
echo "== run_end_record"; head -c 6000 "$N/run_end_record.json" 2>/dev/null; echo
echo "== step_log (last 3)"; tail -3 "$N/step_log_rank0.jsonl" | cut -c1-500
echo "== timing (last 6)"; tail -6 "$N/timing_rank0.jsonl" | cut -c1-500
echo "== checkpoints"; ls -la --time-style=full-iso /home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0010/checkpoints | tail -8
echo "== kernel log lines about GPU, OOM or killed processes (may be restricted)"
dmesg -T 2>&1 | grep -i -E 'xid|nvrm|oom|out of memory|killed process|denied|not permitted' | tail -30
echo "== this task's processes"
ps -o pid,etime,rss,args -u thsxw | grep -E 'womd_throughput|verify_throughput|build_womd' | grep -v grep
echo "== dry log tail"; tail -4 /home/thsxw/mtr_formal_241/throughput06_20261206/logs/dry_r1.log | cut -c1-300
echo PROBE06_END
