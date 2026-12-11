set -u
# CL829 WOMD: read-only readback of seed 06 attempt a0013 (driver 3796517, child 3796522, work root fr13) after 241
# was unreachable from 04:26 on 2026-12-07 and the user saw on the lab panel that 06 had stopped.
# Written 2026-12-07 10:16 +0800. Supersedes probe_a0013_exit_readback.sh (handoff_20261206; kept, not run) for this
# case: same reads plus host boot and shutdown records, the NAS mount (with timeouts, a dead mount must not hang the
# call), all of a0013's lineage rows and the resume checkpoint of a0012 epoch 30. Purpose: tell a CUDA timeout from a
# host or network outage, and find the last complete checkpoint. No writes, no signals, nothing restarted.
# The end marker PROBE_A0013_END and the section titles read by facts13_from_probe.py are unchanged.
date -Iseconds
echo "== boot"; uptime; uptime -s; who -b; cat /proc/sys/kernel/random/boot_id
echo "== reboot and shutdown records"; last -x -F -n 10 reboot shutdown 2>&1 | head -14
echo "== boots"; timeout 10 journalctl --list-boots --no-pager 2>&1 | tail -4
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
free -m
df -B1 /home/thsxw/mtr_formal_241
echo "== nas mount"; timeout 10 findmnt -T /mnt/evo/thsxw/mtr_formal_241_evo_20261202 2>&1; timeout 10 df -B1 /mnt/evo/thsxw/mtr_formal_241_evo_20261202 2>&1
W=/home/thsxw/mtr_formal_241/fr13
echo "== fr13 listing"; ls -la --time-style=full-iso "$W"
echo "== fr13/s20261006 listing"; ls -la --time-style=full-iso "$W/s20261006"
echo "== serial_exit"; cat "$W/serial_exit.json" 2>/dev/null; echo
echo "== s20261006 exit"; cat "$W/s20261006/exit.json" 2>/dev/null; echo
echo "== driver and child presence"
for p in 3796517 3796522; do if [ -d /proc/$p ]; then echo "$p present $(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-200)"; else echo "$p absent"; fi; done
echo "== s20261006 stdout"; cat "$W/s20261006/stdout.txt"
echo "== s20261006 stderr (last 120 lines)"; tail -120 "$W/s20261006/stderr.txt"
O=/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0013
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
echo "== lineage (all rows)"; wc -l "$O/RUN_LINEAGE.jsonl"; cut -c1-2500 "$O/RUN_LINEAGE.jsonl"
echo "== checkpoints"; ls -la --time-style=full-iso "$O/checkpoints" | tail -12
P=/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0012/checkpoints
echo "== a0012 epoch 30 checkpoint"; ls -la --time-style=full-iso "$P" | grep -E 'epoch=030|epoch=031'
echo "== this task's processes"
ps -o pid,etime,rss,args -u thsxw | grep -E 'womd_throughput|verify_throughput|build_womd|run_three_seeds|entry_launcher' | grep -v grep
echo PROBE_A0013_END
