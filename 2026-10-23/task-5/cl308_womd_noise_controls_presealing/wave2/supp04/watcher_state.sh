#!/bin/bash
# Read-only: the local waits of this task, from the process list and the watcher's output directory.
cd "$(dirname "$0")/.." || exit 1
echo "now $(date '+%F %T %z')"
echo "--- local processes (s67 wait, watcher, its current call)"
powershell.exe -NoProfile -Command "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { \$_.CommandLine -match 's67_w2_wait|watch_w2|s78_w2_watch' } | ForEach-Object { '{0} {1} {2}' -f \$_.ProcessId, \$_.CreationDate, \$_.CommandLine.Substring([Math]::Max(0, \$_.CommandLine.Length - 80)) }"
echo "--- watcher files"
ls -l records/watch
echo "--- watcher script digests"
sha256sum -c records/WATCH_PRE_RUN.sha256
