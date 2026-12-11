#!/bin/bash
# Local liveness of watch_w2b.py (audit W10): the repeater itself, not its children, and the age of its newest instance
# or raw file (a round lasts about 10 minutes; one without an event writes its raw file at its end).  Read-only.
# Supersedes supp04/watcher_state.sh for chain W2B.  Exit 1 unless exactly one repeater and a file younger than 14 min.
cd "$(dirname "$0")/.." || exit 2
echo "now $(date '+%F %T %z')"
P=$(powershell.exe -NoProfile -Command "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { \$_.CommandLine -match 'resume01.watch_w2b\.py' } | ForEach-Object { '{0} {1} {2}' -f \$_.ProcessId, \$_.CreationDate, \$_.CommandLine }" | tr -d '\r')
echo "repeater [$P]"
N=$(printf '%s\n' "$P" | grep -c 'watch_w2b')
F=$(ls -t records/watch_w2b | head -n 1)
AGE=$(( $(date +%s) - $(stat -c %Y "records/watch_w2b/$F") ))
echo "newest $F age_s $AGE"
sha256sum -c records/WATCH_W2B_PRE_RUN.sha256 || exit 1
[ "$N" = 1 ] && [ "$AGE" -le 840 ]
