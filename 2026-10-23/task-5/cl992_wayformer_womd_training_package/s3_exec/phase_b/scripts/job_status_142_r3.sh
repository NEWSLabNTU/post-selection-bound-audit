set -u
# r3 of job_status_142_r2.sh (28232649..., which stays as delivered; it reads the step 4-5 receipts): read-only status
# of the steps 6-8 jobs (logs/jobs/*step678*) and their outputs.  Liveness by /proc/<pid> (owner 2026-12-07 22:47:
# status by /proc; poll output is kept, so nothing here is sent to the null device: absent files are guarded instead).
# Writes nothing.  No here-documents.
export LC_ALL=C
W=/tmp3/thsxw_wf/womd_v1
cnt() { local n=0 f; for f in "$@"; do [ -e "$f" ] && n=$((n + 1)); done; echo $n; }
lastn() { [ -e "$2" ] && tail -n "$1" "$2"; return 0; }
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
for J in "$W"/logs/jobs/*step678*/; do
  [ -d "$J" ] || continue
  J=${J%/}
  echo "== JOB $(basename "$J")"
  for f in launch.json start.json exit.json; do [ -e "$J/$f" ] && echo "$f $(cat "$J/$f")"; done
  if [ ! -e "$J/exit.json" ]; then
    p=""; [ -e "$J/pid.txt" ] && p=$(cat "$J/pid.txt")
    if [ -n "$p" ] && [ -d "/proc/$p" ]; then echo "RUNNING pid=$p $(grep '^State:' /proc/$p/status | tr -s ' \t' ' ') etimes=$(ps -o etimes= -p "$p")"; else echo "NO_EXIT pid=$p not running"; fi
  fi
  echo "-- stdout.txt (last 12)"; lastn 12 "$J/stdout.txt"
  echo "-- resource_log.txt (last 1)"; lastn 1 "$J/resource_log.txt"
  [ -e "$J/repack.out" ] && { echo "-- repack.out (last 3)"; tail -n 3 "$J/repack.out"; }
done
D=$W/logs/full_controller
if [ -d "$D" ]; then
  echo "== controller"
  lastn 3 "$D/status.jsonl" | cut -c1-320
  if [ -e "$D/throttle.jsonl" ]; then
    echo "throttle rows=$(wc -l < "$D/throttle.jsonl") last: $(tail -n 1 "$D/throttle.jsonl" | grep -oE '"(action|n|stop|gate_hold|mtr_exempt)": ("[A-Z_0-9 ]*"|[0-9]+|null|true|false)' | tr '\n' ' ')"
  fi
  [ -e "$D/determinism_00008.json" ] && echo "determinism $(cat "$D/determinism_00008.json")"
  [ -e "$D/exit.json" ] && echo "controller_exit $(tr -d '\n ' < "$D/exit.json" | cut -c1-400)"
fi
echo "== counts raw_DONE=$(cnt $W/cache_raw/*/DONE.json) wf_keys=$(cnt $W/p8/wf_keys/*.jsonl) lzf_DONE=$(cnt $W/cache_lzf/*/DONE_LZF.json) lzf_roots=$(cnt $W/cache_lzf/training-*)"
for d in step6 step7 step8; do
  for f in "$W"/receipts/$d/*; do
    [ -f "$f" ] || continue
    echo "RECEIPT $d/$(basename "$f") last=[$(grep -v '^[[:space:]]*$' "$f" | tail -n 1 | cut -c1-200)]"
  done
done
echo "== own processes"
ps -u "$(id -u)" -o pid=,etimes=,rss=,stat=,args= | grep -E 's3_write_wf\.py|s3_controller_wf_r4a\.py|repack_h5\.py|s3checks_r2\.py|verify_repack\.py|step678' | grep -v grep | cut -c1-220 || echo "NONE"
echo "== df/mem/load"; df -B1 /tmp3 | tail -n 1; grep MemAvailable /proc/meminfo; cat /proc/loadavg
echo "== MTR pid dir"; [ -d /proc/632320 ] && echo "PID632320 present" || echo "PID632320 absent"
echo "CLOCK_END $(date '+%F %T %z')"
