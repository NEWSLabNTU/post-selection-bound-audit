#!/usr/bin/env bash
# Night watch loop r2 (2026-12-07 13:5x: judge_poll_r2.py; code 60 = driver waiting for GPU memory, keep polling): poll seed 06 on 241 with one read-only ssh_log call every INTERVAL seconds and
# exit on anything other than "training", so that the waiting Claude session is woken and acts.
# usage: bash poll_loop.sh POLL_SCRIPT_ABS INTERVAL_S FIRST_DELAY_S MAX_POLLS
# Writes only POLL_LOG.txt here and the wrapper's own ssh_log records. Sends no signal; never touches training.
set -u
T5="D:/Codex/2026-10-23/task-5"
HERE="$T5/cl829_mtr_formal_training_entry/exec/handoff_20261206/night_watch_20261207"
SCRIPT="$1"; INTERVAL="$2"; FIRST="$3"; MAX="$4"
LOG="$HERE/POLL_LOG.txt"
cd "$T5" || exit 99
fails=0
sleep "$FIRST"
for i in $(seq 1 "$MAX"); do
  out=$(PYTHONIOENCODING=utf-8:backslashreplace python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script "$SCRIPT" --timeout 180 2>&1)
  n=$(printf '%s\n' "$out" | grep -o '\[ssh_log\] #[0-9]*' | tail -n 1 | tr -dc '0-9')
  d=""
  if [ -n "$n" ]; then d="cl131_post_seed2_tools/phase_b/ssh_log/$(printf '%04d' "$n")_10.4.42.241"; fi
  line=$(python -I -S -B "$HERE/judge_poll_r2.py" "$d" "$SCRIPT"); rc=$?
  printf '%s poll %s/%s rc=%s %s\n' "$(date '+%Y-%m-%d %H:%M:%S %z')" "$i" "$MAX" "$rc" "$line" >> "$LOG"
  case "$rc" in
    0|60) fails=0 ;;
    20) fails=$((fails+1))
        if [ "$fails" -ge 2 ]; then echo "EXIT 20 after $fails failed polls: $line"; exit 20; fi ;;
    *) echo "EXIT $rc: $line"; exit "$rc" ;;
  esac
  if [ "$i" -lt "$MAX" ]; then sleep "$INTERVAL"; fi
done
echo "EXIT 50 reached $MAX polls: $line"
exit 50
