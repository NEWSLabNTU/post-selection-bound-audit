#!/usr/bin/env bash
# Poll loop r3 (2026-12-07 19:5x): poll_loop_r2.sh with judge_poll_r3.py (seed-neutral keys; seeds 07 and 08).
# One read-only ssh_log call every INTERVAL seconds; exits on anything other than training, waiting (60) or starting (61),
# so that the waiting Claude session is woken and acts. New: after MAX_WAIT consecutive 60/61 polls it exits 62, so a
# driver that keeps waiting (previous seed's NAS receipts, GPU memory) or a child that never starts is looked at.
# usage: bash poll_loop_r3.sh POLL_SCRIPT_ABS INTERVAL_S FIRST_DELAY_S MAX_POLLS MAX_WAIT
# Writes only POLL_LOG.txt here and the wrapper's own ssh_log records. Sends no signal; never touches training.
set -u
T5="D:/Codex/2026-10-23/task-5"
HERE="$T5/cl829_mtr_formal_training_entry/exec/handoff_20261206/night_watch_20261207"
SCRIPT="$1"; INTERVAL="$2"; FIRST="$3"; MAX="$4"; MAX_WAIT="$5"
LOG="$HERE/POLL_LOG.txt"
cd "$T5" || exit 99
fails=0
waits=0
sleep "$FIRST"
for i in $(seq 1 "$MAX"); do
  out=$(PYTHONIOENCODING=utf-8:backslashreplace python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script "$SCRIPT" --timeout 180 2>&1)
  n=$(printf '%s\n' "$out" | grep -o '\[ssh_log\] #[0-9]*' | tail -n 1 | tr -dc '0-9')
  d=""
  if [ -n "$n" ]; then d="cl131_post_seed2_tools/phase_b/ssh_log/$(printf '%04d' "$n")_10.4.42.241"; fi
  line=$(python -I -S -B "$HERE/judge_poll_r3.py" "$d" "$SCRIPT"); rc=$?
  printf '%s poll %s/%s rc=%s %s\n' "$(date '+%Y-%m-%d %H:%M:%S %z')" "$i" "$MAX" "$rc" "$line" >> "$LOG"
  case "$rc" in
    0) fails=0; waits=0 ;;
    60|61) fails=0; waits=$((waits+1))
        if [ "$waits" -ge "$MAX_WAIT" ]; then echo "EXIT 62 after $waits waiting polls: $line"; exit 62; fi ;;
    20) fails=$((fails+1))
        if [ "$fails" -ge 2 ]; then echo "EXIT 20 after $fails failed polls: $line"; exit 20; fi ;;
    *) echo "EXIT $rc: $line"; exit "$rc" ;;
  esac
  if [ "$i" -lt "$MAX" ]; then sleep "$INTERVAL"; fi
done
echo "EXIT 50 reached $MAX polls: $line"
exit 50
