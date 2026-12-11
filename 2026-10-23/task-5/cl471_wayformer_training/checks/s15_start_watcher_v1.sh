#!/usr/bin/env bash
# CL522 ruling item D (approved): /home is back above its line, so run the approved watcher again without the acked disk,
# `bash remote/watch_launch_v4_1.sh launch`.  New file beside checks/s08_start_watcher_v1.sh (single use, with the ack).
# Differences from that file: no acked disk, and the pid file name.  The freeze hold is untouched.
cd "$(dirname "$0")/.." || exit 90
set -C
F=records/s15_watcher_winpid.txt
if [ -e "$F" ]; then echo "already started once: $F exists"; exit 91; fi
bash remote/watch_launch_v4_1.sh launch >> raw/watch_launch_v4_1.log 2>&1 &
p=$!
sleep 2
{ echo "STARTED $(date -Iseconds)"; echo "ARGS launch"; echo "MSYS_PID $p"; echo "WINPID $(cat /proc/$p/winpid)"; } > "$F"
wait "$p"
rc=$?
echo "$(date -Iseconds) WATCHER_EXIT rc=$rc" >> raw/watch_launch_v4_1.log
exit "$rc"
