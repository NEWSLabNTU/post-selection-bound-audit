#!/usr/bin/env bash
# CL471 after the /home alarm (exit 7): run the approved watcher as report 06 section 4.2 says, `bash remote/watch_launch_v4_1.sh launch home`.
# New file beside checks/s07_start_watcher_v1.sh (which refuses a second run).  Differences: the acked disk and the pid file name.
cd "$(dirname "$0")/.." || exit 90
set -C
F=records/s08_watcher_winpid.txt
if [ -e "$F" ]; then echo "already started once: $F exists"; exit 91; fi
bash remote/watch_launch_v4_1.sh launch home >> raw/watch_launch_v4_1.log 2>&1 &
p=$!
sleep 2
{ echo "STARTED $(date -Iseconds)"; echo "ARGS launch home"; echo "MSYS_PID $p"; echo "WINPID $(cat /proc/$p/winpid)"; } > "$F"
wait "$p"
rc=$?
echo "$(date -Iseconds) WATCHER_EXIT rc=$rc" >> raw/watch_launch_v4_1.log
exit "$rc"
