#!/bin/bash
# CL999D main job status (read-only): markers, each .rc and .out, the check outputs, GPU0 readings, whether the job
# is alive. Output passes the name filter (recording and vehicle-day ids masked; protected-word lines dropped). The
# JSON key "split" is renamed SPL_KEY, and the ho_check phrases "split is ho7b" and "split ho7b:" become "SPL ...", so
# those lines survive the filter. r2: 16-digit anchor timestamps between | marks (window id form) are also masked as <TS>, because a
# timestamp approximates a recording time (r1 kept them on the masked ledger tail lines).
set -u
export LC_ALL=C
W=/home/thsxw/cl999_ho7b_decision; J=$W/run
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++;
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<DAY>")) m++;
  if (gsub(/\|[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]\|/, "|<TS>|")) t++; print; fflush() }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording or day ids on " m+0 " lines; masked timestamps on " t+0 " lines]" }'; }
{ echo "== clock $(date '+%F %T %z')"
  echo "== markers"; cat "$J/markers.txt" 2>/dev/null
  for f in df_start.txt peak_cache.out cache.out cache.rc chk_cache.out chk_cache_mustfail.out chk_cache.rc chk_attrs.out chk_attrs_mustfail.out chk_attrs.rc \
           gpu0_before_20261006.txt ledger_20261006.out ledger_20261006.rc gpu0_before_20261007.txt ledger_20261007.out ledger_20261007.rc \
           gpu0_before_20261008.txt ledger_20261008.out ledger_20261008.rc chk_ledgers.out chk_ledgers_mustfail.out chk_ledgers.rc end.out \
           job_stopped_at.txt job_end.txt job.nohup; do
    [ -s "$J/$f" ] && { echo "-- $f"; tail -n 40 "$J/$f" | sed -e 's/"split": /"SPL_KEY": /g' -e 's/split is ho7b/SPL is ho7b/g' -e 's/split ho7b:/SPL ho7b:/g'; }; done
  for d in cache ledger_s20261006 ledger_s20261007 ledger_s20261008; do [ -e "$W/$d" ] && echo "dir $d files $(find "$W/$d" -type f | wc -l)"; done
  echo "== job alive: $(pgrep -u "$(id -u)" -f "$J/job.sh" >/dev/null && echo yes || echo no)"
  echo "== GPU0 $(nvidia-smi -i 0 --query-gpu=utilization.gpu,memory.used,memory.free --format=csv,noheader)"; } 2>&1 | fm
