#!/usr/bin/env bash
# poll_s08_mtr_end_142.sh: read-only, on 142. Reports whether MTR run bb2dada5 (a0002) has its run_end_record.json
# (path from MTR_WATCH_BINDING_S08_RECORD_r1.json: output/runs/run_id/) and whether the bound MTR process
# (pid 632320, start ticks 278703683) still exists. Stat and /proc reads only; the record is not opened.
set -u
end='/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9/run_end_record.json'
echo "=== remote at $(date '+%F %T')"
if test -e "$end"; then
  echo "MTR_END_RECORD present size=$(stat -c %s "$end") mtime=$(stat -c %y "$end")"
else
  echo "MTR_END_RECORD absent"
fi
if test -r /proc/632320/stat; then
  ticks=$(sed 's/^.*) //' /proc/632320/stat | awk '{print $20}')
  if [ "$ticks" = "278703683" ]; then echo "MTR_PID 632320 alive same_process"; else echo "MTR_PID 632320 alive other_process ticks=$ticks"; fi
else
  echo "MTR_PID 632320 gone"
fi
