#!/usr/bin/env bash
# CL471 local watcher v4.1 (supplement 06; supersedes v4 651040d5, which cannot see formal_daemon_v3_1): v2's checks, plus the free space of 142 /home and /tmp3 in every round.
# usage: watch_launch_v4_1.sh [launch|alerts] [acked disks, e.g. home or tmp3 or home,tmp3] [once]
#   exit 0 launched and both first seeds passed 1,000 steps (mode launch); 5 daemon gone; 6 any ALERT_*.txt;
#   exit 7 free space below its line (report only: nothing is stopped, moved or deleted; restart with that disk acked to keep watching);
#   exit 9 a single round finished (argument once).  An unreachable host skips the round (supplement 02).
# Lines derived by checks/s05_thresholds_v1.py (records/s05_thresholds_v1.txt):
HOME_LINE=82000000000          # /home: what we still write there + the fastest observed decline for the time it takes to get an answer
TMP3_BASE=278849018880         # /tmp3: the entry's free floor + the quota of three runs
TMP3_PER_BATCH=73000000000  # /tmp3: added for every batch that is not repacked yet (largest raw + largest lzf directory)
MODE=${1:-launch}; ACK=",${2:-},"; ONCE=${3:-}
K="$(cd "$(dirname "$0")" && pwd)/known_hosts_142"; O="-o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o UserKnownHostsFile=$K -o PasswordAuthentication=no"
pause() { [ "$ONCE" = once ] && exit 9; sleep 600; }
while true; do
  if ! ssh -o BatchMode=yes -o ConnectTimeout=15 thsxw@10.4.42.241 true </dev/null >/dev/null 2>&1; then echo "$(date -Iseconds) 241 unreachable: poll skipped, no disk reading this round (supplement 02: no exit; pipeline_local reconnects)"; pause; continue; fi
  r=$(ssh $O thsxw@10.2.15.142 'nvidia-smi -L >/dev/null; n=$(ls /tmp3/thsxw_wf/train/formal-s2026100[67]-v*.first1000.json 2>/dev/null | wc -l); a=$(ls /tmp3/thsxw_wf/train/ALERT_*.txt 2>/dev/null | wc -l); d=$(pgrep -u thsxw -f "[t]ools/formal_daemon_v3_1[.]py" | wc -l); ok=$(ls /tmp3/thsxw_wf/repack/markers/*.ok 2>/dev/null | wc -l); s=$(test -e /tmp3/thsxw_wf/repack/lzf/SHA256SUMS_LZF.txt && echo yes || echo no); h=$(df -B1 --output=avail /home 2>/dev/null | tail -1 | tr -d " "); t=$(df -B1 --output=avail /tmp3 2>/dev/null | tail -1 | tr -d " "); echo "first1000=$n alerts=$a daemon=$d ok=$ok sums=$s home_avail=$h tmp3_avail=$t last=$(tail -1 /tmp3/thsxw_wf/formal_logs/formal_daemon_v3_1.log 2>/dev/null | cut -c1-140)"' < /dev/null)
  if ! [[ $r =~ ^first1000=([0-9]+)\ alerts=([0-9]+)\ daemon=([0-9]+)\ ok=([0-9]+)\ sums=(yes|no)\ home_avail=([0-9]*)\ tmp3_avail=([0-9]*)\ last= ]]; then echo "$(date -Iseconds) [$MODE] 142 gave no complete reading: poll skipped"; pause; continue; fi
  n=${BASH_REMATCH[1]}; a=${BASH_REMATCH[2]}; d=${BASH_REMATCH[3]}; ok=${BASH_REMATCH[4]}; h=${BASH_REMATCH[6]}; t=${BASH_REMATCH[7]}
  left=$(( ok < 20 ? 20 - ok : 0 )); tline=$(( TMP3_BASE + left * TMP3_PER_BATCH ))
  echo "$(date -Iseconds) [$MODE] $r | lines home=$HOME_LINE tmp3=$tline acked=$ACK"
  low=""
  for pair in "home:$h:$HOME_LINE" "tmp3:$t:$tline"; do
    IFS=: read -r name have need <<< "$pair"
    if [ -z "$have" ]; then echo "DISK_UNREAD $name"; continue; fi
    if [ "$have" -lt "$need" ]; then echo "DISK_LOW $name avail=$have line=$need (report only)"; case "$ACK" in *",$name,"*) ;; *) low=1;; esac; fi
  done
  if [ "$a" -gt 0 ]; then echo "ALERT_PRESENT"; exit 6; fi
  if [ "$d" -eq 0 ]; then echo "DAEMON_GONE"; exit 5; fi
  if [ -n "$low" ]; then echo "DISK_ALARM"; exit 7; fi
  if [ "$MODE" = launch ] && [ "$n" -ge 2 ]; then echo "LAUNCHED_AND_1000"; exit 0; fi
  pause
done
