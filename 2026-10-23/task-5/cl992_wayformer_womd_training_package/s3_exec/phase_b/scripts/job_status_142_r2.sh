set -u
# r2 of job_status_142.sh (e24e9b06..., never ran: ssh142.py refused its liveness test by a denied word); liveness now by /proc/<pid>.
# CL992-S3 phase B: read-only status of the detached jobs under /tmp3/thsxw_wf/womd_v1/logs/jobs and of their receipts.
# Prints per job: launch.json, start.json, exit.json (or RUNNING/NO_EXIT with the pid's state), the last lines of
# stdout.txt and resource_log.txt; the last line of every receipt under receipts/step4 and receipts/step5; per writer
# run (pre, p7a, p7b) pipeline_exit.json, the status of pilot_result.json, writer_stop.json if present, and the sizes
# of the root's 0.h5 and file_list.pkl; own s3_write_wf.py processes.  Writes nothing.  No here-documents.
export LC_ALL=C
W=/tmp3/thsxw_wf/womd_v1
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
for J in "$W"/logs/jobs/*/; do
  [ -d "$J" ] || continue
  J=${J%/}
  echo "== JOB $(basename "$J")"
  for f in launch.json start.json exit.json; do [ -e "$J/$f" ] && echo "$f $(cat "$J/$f")"; done
  if [ ! -e "$J/exit.json" ]; then
    p=$(cat "$J/pid.txt" 2>/dev/null)
    if [ -n "$p" ] && [ -d "/proc/$p" ]; then echo "RUNNING pid=$p $(ps -o etimes=,stat= -p "$p")"; else echo "NO_EXIT pid=$p not running"; fi
  fi
  echo "-- stdout.txt (last 15)"; tail -n 15 "$J/stdout.txt" 2>/dev/null
  echo "-- resource_log.txt (last 2)"; tail -n 2 "$J/resource_log.txt" 2>/dev/null
done
for d in step4 step5; do
  for f in "$W"/receipts/$d/*; do
    [ -f "$f" ] || continue
    echo "RECEIPT $d/$(basename "$f") last=[$(grep -v '^[[:space:]]*$' "$f" | tail -n 1)]"
  done
done
for run in pre p7a p7b; do
  L=$W/logs/$run/00008
  [ -e "$L" ] || { echo "RUN $run absent"; continue; }
  echo "RUN $run pipeline_exit=$(cat "$L/pipeline_exit.json" 2>/dev/null || echo none) pilot_status=$(grep -o '"status": "[A-Z_]*"' "$L/pilot_result.json" 2>/dev/null || echo none) writer_stop=$([ -e "$L/writer_stop.json" ] && echo yes || echo no)"
  [ -e "$L/writer_stop.json" ] && head -c 600 "$L/writer_stop.json" && echo
done
for root in "$W"/pre/cache_raw/training-00008 "$W"/p7/a/cache_raw/training-00008 "$W"/p7/b/cache_raw/training-00008; do
  [ -d "$root" ] && echo "ROOT $root $(stat -c '%n=%s' "$root"/0.h5 "$root"/file_list.pkl 2>/dev/null | tr '\n' ' ')"
done
echo "== own writer processes"
ps -u "$(id -u)" -o pid=,etimes=,rss=,stat=,args= | grep -E 's3_write_wf\.py|s3_config_wf\.py|s3checks_r2\.py' | grep -v grep || echo "NONE"
echo "== df/mem/load"; df -B1 /tmp3 | tail -n 1; grep MemAvailable /proc/meminfo; cat /proc/loadavg
echo "CLOCK_END $(date '+%F %T %z')"
