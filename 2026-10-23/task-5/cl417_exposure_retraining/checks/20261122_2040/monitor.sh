# CL417 supplement 08 poll. usage: bash monitor.sh RUN_NAME TICKS INTERVAL_S
# Sends only the read-only probe through the original ssh_log.py; one new record per tick, never overwritten (set -C).
# Exits on: process gone, end record, alert, stale log, evo below 50 GB, M_Y deployed, or 4 failed probes in a row.
set -u
set -C
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_2040
P=/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b
R=$D/records/$1
mkdir "$R" || { echo "STOP: $R exists"; exit 3; }
sha256sum "$D/monitor.sh" "$D/monitor_probe.sh" > "$R/scripts.sha256"
fails=0
i=0
while [ "$i" -lt "$2" ]; do
  i=$((i+1))
  f=$R/tick_$i.txt
  ( cd "$P" && timeout 100 python ssh_log.py 10.4.42.241 --script "$(cygpath -m "$D/monitor_probe.sh")" --timeout 90 ) > "$f" 2>&1
  if grep -q '^probe_end' "$f"; then
    fails=0
    if grep -qE 'GONE|terminal=present|alerts=[1-9]|_stale=yes|evo_below_50GB=yes|my_deployed=yes' "$f"; then
      echo "ATTENTION tick=$i record=$f"; cat "$f"; exit 0
    fi
    echo "ok tick=$i $(head -n 1 "$f") $(grep '^steps=' "$f")"
  else
    fails=$((fails+1))
    echo "probe_failed tick=$i in_a_row=$fails record=$f"
    if [ "$fails" -ge 4 ]; then echo "ATTENTION probe failing"; cat "$f"; exit 0; fi
  fi
  if [ "$i" -lt "$2" ]; then sleep "$3"; fi
done
echo "poll_end ticks=$i"
