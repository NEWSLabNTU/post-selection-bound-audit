#!/usr/bin/env bash
# CL1008 side B, rehearsal D01 read-back (read-only): did the detached stand-in waiter finish after its SSH call ended?
set -u
D=/tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter/rehearsal/D01
date -Is
sed 's/"argv".*"kind"/"kind"/' "$D/run/events.jsonl" | cut -c1-260
cat "$D/calls.log"
cat "$D/run.nohup"
pid=$(head -1 "$D/run/events.jsonl" | sed 's/.*"pid": \([0-9]*\).*/\1/')
if test -r "/proc/$pid/stat"; then echo "D01_WAITER_LIVE $pid"; else echo "D01_WAITER_ABSENT $pid"; fi
tail -1 "$D/run/events.jsonl" | grep -q '"kind": "done"' && echo "D01_DONE" || echo "D01_NOT_DONE"
date -Is
