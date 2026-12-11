#!/bin/bash
# CL308 host-side stage runner: admission, one confined worker (normal CPU priority, ionice best-effort 4 per
# RESUME7 ruling 2; was nice 19 + ionice idle), bounded monitor, rc record.
#   stage.sh NAME MODE NEED_BYTES <python args for the sandbox>
# Exit codes: worker rc; 8 deferred by admission; 9 stopped by admission; 7 an existing STOP / YIELD record.
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work; S=$W/status
NAME=$1; MODE=$2; NEED=$3; shift 3
if ls "$S"/STOP* >/dev/null 2>&1 || [ -e "$S/YIELD" ]; then echo "$(date -Ins) $NAME blocked: STOP/YIELD present" >> "$S/stages.log"; exit 7; fi
python3 "$T/code/admission.py" entry "$NAME" "$MODE" "$NEED" >> "$S/admission.jsonl"; AD=$?
if [ "$AD" != 0 ]; then echo "$(date -Ins) $NAME admission rc=$AD (8 defer, 9 stop)" >> "$S/stages.log"; exit $AD; fi
echo "$(date -Ins) $NAME start mode=$MODE" >> "$S/stages.log"
date +%s.%N > "$S/$NAME.start"
ionice -c2 -n4 "$T/code/sandbox.sh" "$MODE" "$@" > "$W/logs/$NAME.log" 2>&1 &
WPID=$!
echo "$WPID" > "$S/$NAME.pid"
while [ -d "/proc/$WPID" ]; do
  sleep 60
  [ -d "/proc/$WPID" ] && python3 "$T/code/admission.py" monitor "$NAME" >> "$S/monitor.jsonl"
done
wait "$WPID"; RC=$?
date +%s.%N > "$S/$NAME.end"
echo "$RC" > "$S/$NAME.rc"
echo "$(date -Ins) $NAME end rc=$RC" >> "$S/stages.log"
exit "$RC"
