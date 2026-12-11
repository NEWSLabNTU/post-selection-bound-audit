# CL417 M_X poll (supplement 09 section 3.5). usage: bash poll2.sh RUN_NAME TICKS INTERVAL_S
# One read-only probe per tick through ssh_log.py; one new record per tick (set -C). Exits, and so wakes the session, on any attention
# verdict or after 4 probes in a row without a complete answer.
set -u
set -C
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_supp09_s1
P=/d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b
R=$D/records/$1
mkdir "$R" || { echo "STOP: $R exists"; exit 3; }
sha256sum "$D/poll2.sh" "$D/poll2_probe.sh" "$D/poll2_verdict.sh" > "$R/scripts.sha256"
fails=0
i=0
while [ "$i" -lt "$2" ]; do
  i=$((i+1))
  f=$R/tick_$i.txt
  ( cd "$P" && timeout 100 python ssh_log.py 10.4.42.241 --script "$(cygpath -m "$D/poll2_probe.sh")" --timeout 90 ) > "$f" 2>&1
  v=$(bash "$D/poll2_verdict.sh" "$f")
  echo "tick=$i $v $(grep '^time=' "$f") $(grep '^steps=' "$f")"
  case $v in
    ok) fails=0;;
    incomplete) fails=$((fails+1)); if [ "$fails" -ge 4 ]; then echo "ATTENTION probe failing"; cat "$f"; exit 0; fi;;
    *) echo "ATTENTION"; cat "$f"; exit 0;;
  esac
  if [ "$i" -lt "$2" ]; then sleep "$3"; fi
done
echo "poll_end ticks=$i"
