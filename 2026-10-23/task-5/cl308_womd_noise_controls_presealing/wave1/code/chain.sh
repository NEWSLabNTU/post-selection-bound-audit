#!/bin/bash
# CL308 sequential chain: each line of the plan file is "NAME MODE NEED_BYTES python-args..."; stops at the first
# nonzero rc (a STOP record is written for worker failures; deferrals and yields leave resumable state).
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; S=$T/work/status
PLAN=$1
echo "$(date -Ins) chain start $PLAN $(sha256sum "$PLAN" | cut -d' ' -f1)" >> "$S/stages.log"
while read -r NAME MODE NEED ARGS; do
  [ -z "$NAME" ] && continue
  case "$NAME" in \#*) continue;; esac
  # shellcheck disable=SC2086
  "$T/code/stage.sh" "$NAME" "$MODE" "$NEED" $ARGS; RC=$?
  if [ "$RC" != 0 ]; then
    if [ "$RC" != 8 ] && [ "$RC" != 7 ] && ! [ -e "$S/YIELD" ]; then
      echo "$(date -Ins) stage $NAME rc=$RC" > "$S/STOP_$NAME"
    fi
    echo "$(date -Ins) chain halted at $NAME rc=$RC" >> "$S/stages.log"
    exit "$RC"
  fi
done < "$PLAN"
echo "$(date -Ins) chain done $PLAN" >> "$S/stages.log"
