# Section 2 (research 11, 2026-12-25): stop research 11's own duplicate hashing job hash_01 (idle I/O class, started
# late at 20:45 by step 3), keeping hash_02.  Only the process group whose leader's command line names hash_01.start_ns
# in /home/thsxw/cl1329_deep_1225/sec2 and whose child is sha256sum PID 2406238; nothing else is touched or deleted.
set -u
echo "STEP host $(date '+%F %T %z')"
C=2406238
if ! ps -o args= -p "$C" | grep -qF "sha256sum /home/thsxw/womd_recv_v1/"; then echo "STOP child not found"; exit 3; fi
P=$(ps -o ppid= -p "$C" | tr -d ' ')
G=$(ps -o pgid= -p "$C" | tr -d ' ')
echo "CHILD $C PARENT $P PGID $G"
ps -o pid,pgid,etime,args -p "$P" | cut -c1-220
if ! ps -o args= -p "$P" | grep -qF "hash_01.start_ns"; then echo "STOP parent is not hash_01"; exit 3; fi
if [ "$G" != "$P" ]; then echo "STOP parent is not the group leader"; exit 3; fi
kill -TERM -- "-$G"
sleep 2
ps -eo pid,pgid,etime,args | grep -F "sha256sum /home/thsxw/womd_recv_v1/" | grep -v grep | cut -c1-160
ls -la /home/thsxw/cl1329_deep_1225/sec2 | cut -c1-160
date '+DATE %F %T %z'
