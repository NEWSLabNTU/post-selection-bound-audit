#!/usr/bin/env bash
# CL543: read-only local facts for the R5 stop report.  Signals nothing, connects nowhere, judges nothing.
#   the old watcher's working directory (not printed by step 1); whether the rehearsal's own pids are gone;
#   the ssh client's effective timeouts for the watcher's two kinds of call (ssh -G connects nowhere; four keys printed, nothing else);
#   a parse of the unrun candidates (bash -n executes nothing).
# usage: bash checks/s16_local_facts_v1.sh
cd "$(dirname "$0")/.." || exit 90
echo "NOW $(date -Iseconds) self=$$"
for p in 27845 27842 42838 42832; do
  if [ -d "/proc/$p" ]; then echo "CWD msys=$p winpid=$(cat "/proc/$p/winpid") cwd=$(readlink "/proc/$p/cwd")"; else echo "GONE msys=$p"; fi
done
for p in 27838 44115 44120 44121 45197 46263 46264; do
  if [ -d "/proc/$p" ]; then echo "PID msys=$p present"; else echo "PID msys=$p absent"; fi
done
keys='^(connecttimeout|serveraliveinterval|serveralivecountmax|tcpkeepalive) '
ssh -G -o BatchMode=yes -o ConnectTimeout=15 thsxw@10.4.42.241 | grep -E "$keys" | sed 's/^/SSH241 /'
ssh -G -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o PasswordAuthentication=no thsxw@10.2.15.142 | grep -E "$keys" | sed 's/^/SSH142 /'
for f in checks/s16_end_watcher_v3.sh checks/s16_rehearse_end_watcher_v3.sh; do
  bash -n "$f"
  echo "PARSE rc=$? $f (not executed)"
done
echo END_LOCAL_FACTS
