#!/usr/bin/env bash
# CL471 start, step 3: run the approved watcher exactly as `bash remote/watch_launch_v4_1.sh launch` from the task directory.
# Around it only: append its output to a log, record its Windows pid for the tasklist check, and hand back its exit code.
cd "$(dirname "$0")/.." || exit 90
set -C
F=records/s07_watcher_winpid.txt
if [ -e "$F" ]; then echo "already started once: $F exists"; exit 91; fi
bash remote/watch_launch_v4_1.sh launch >> raw/watch_launch_v4_1.log 2>&1 &
p=$!
sleep 2
{ echo "STARTED $(date -Iseconds)"; echo "MSYS_PID $p"; echo "WINPID $(cat /proc/$p/winpid)"; } > "$F"
wait "$p"
rc=$?
echo "$(date -Iseconds) WATCHER_EXIT rc=$rc" >> raw/watch_launch_v4_1.log
exit "$rc"
