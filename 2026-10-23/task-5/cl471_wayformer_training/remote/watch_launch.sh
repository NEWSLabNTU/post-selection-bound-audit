#!/usr/bin/env bash
# CL471 local watcher (v2, supplement 01).  usage: watch_launch.sh [launch|alerts]
# Every 10 minutes: probe 241 (unreachable -> skip this poll, no exit; supplement 02); then read 142.
#   supplement 02: an unreachable host skips the poll instead of exiting.
#   any /tmp3/thsxw_wf/train/ALERT_*.txt -> exit 6 (both modes); formal daemon gone -> exit 5;
#   mode launch: exit 0 once both first-two seeds have their first1000 summaries.
MODE=${1:-launch}
K="$(cd "$(dirname "$0")" && pwd)/known_hosts_142"; O="-o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o UserKnownHostsFile=$K -o PasswordAuthentication=no"
while true; do
  if ! ssh -o BatchMode=yes -o ConnectTimeout=15 thsxw@10.4.42.241 true </dev/null >/dev/null 2>&1; then echo "$(date -Iseconds) 241 unreachable: poll skipped (supplement 02: no exit; pipeline_local reconnects)"; sleep 600; continue; fi
  r=$(ssh $O thsxw@10.2.15.142 'nvidia-smi -L >/dev/null; n=$(ls /tmp3/thsxw_wf/train/formal-s2026100[67]-v*.first1000.json 2>/dev/null | wc -l); a=$(ls /tmp3/thsxw_wf/train/ALERT_*.txt 2>/dev/null | wc -l); d=$(pgrep -f [t]ools/formal_daemon[.]py | wc -l); ok=$(ls /tmp3/thsxw_wf/repack/markers/*.ok 2>/dev/null | wc -l); s=$(test -e /tmp3/thsxw_wf/repack/lzf/SHA256SUMS_LZF.txt && echo yes || echo no); echo "first1000=$n alerts=$a daemon=$d ok=$ok sums=$s last=$(tail -1 /home/thsxw/wf_train/logs/formal_daemon.log | cut -c1-140)"' < /dev/null)
  echo "$(date -Iseconds) [$MODE] $r"
  case "$r" in *alerts=[1-9]*) echo "ALERT_PRESENT"; exit 6;; esac
  case "$r" in *daemon=0*) echo "DAEMON_GONE"; exit 5;; esac
  if [ "$MODE" = launch ]; then case "$r" in *first1000=2*) echo "LAUNCHED_AND_1000"; exit 0;; esac; fi
  sleep 600
done
