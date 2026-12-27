#!/usr/bin/env bash
# CL1008 side B: fetch the result of the 12-12 08:07 tmux read (read-only).
set -u
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
D=/tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter/morning_read_20261212
ls -la "$D"
cat "$D/runner.log"
echo "TMUX_SESSIONS"; tmux ls
test -e "$D/read_output.txt" || { echo "NO_OUTPUT_YET"; exit 0; }
sha256sum "$D/read_output.txt"
wc -l "$D/read_output.txt"
echo "== non-call/return lines of read_output.txt"
grep -v '"kind": "call"' "$D/read_output.txt" | grep -v '"step": "W1"' | cut -c1-900
