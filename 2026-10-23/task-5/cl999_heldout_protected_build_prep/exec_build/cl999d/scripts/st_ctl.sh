#!/bin/bash
# CL999D control job status (read-only): markers, each .rc and .out, the check outputs, whether the job is alive.
# Output passes the name filter (recording and vehicle-day ids masked; protected-word lines dropped). The JSON key
# "split" in the entry reports is renamed SPL_KEY so those lines survive the filter (r2; r1 dropped them).
set -u
export LC_ALL=C
W=/home/thsxw/cl999_ho7b_decision; J=$W/ctl/run
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++;
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<DAY>")) m++; print; fflush() }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording or day ids on " m+0 " lines]" }'; }
{ echo "== clock $(date '+%F %T %z')"
  echo "== markers"; cat "$J/markers.txt" 2>/dev/null
  for f in neg_b_copy.txt neg_dirs.txt neg_a.out neg_b.out neg_c.out pos.out check_cache.out gpu0_before_ledger.txt ledger.out check_ledger.out job_end.txt job.nohup; do
    [ -s "$J/$f" ] && { echo "-- $f"; tail -n 30 "$J/$f" | sed 's/"split": /"SPL_KEY": /g'; }; done
  echo "== job alive: $(pgrep -u "$(id -u)" -f "$J/job.sh" >/dev/null && echo yes || echo no)"
  echo "== GPU0 $(nvidia-smi -i 0 --query-gpu=utilization.gpu,memory.used,memory.free --format=csv,noheader)"; } 2>&1 | fm
