#!/usr/bin/env bash
# CL447 watch v8: the only way v8 is started or restarted.  v2, supersedes start_v8_v1.sh (kept, never run): the checks
# are start_gate_v1.py's (exact lines, pins, receipts, no second instance).
# argv: <cl447 dir> <release output> <release.sha256> <pins .sha256>
# "exit <n>" is the watch's exit code, as with v7 (a task trailer line may follow it).  Refusal: exit 8, no "exit" line.
set -u -C
B=${1:?}; REL=${2:?}; LIST=${3:?}; PINS=${4:?}
python -B "$B/code/watch_v8/start_gate_v1.py" "$B" "$REL" "$LIST" "$PINS" || exit 8
bash "$B/remote/watch_v3g_v8.sh"
echo "exit $?"
