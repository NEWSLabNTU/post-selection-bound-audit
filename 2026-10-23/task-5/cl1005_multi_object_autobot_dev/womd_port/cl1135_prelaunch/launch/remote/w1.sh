# looks only: prints stage names and times, no values
W=/home/thsxw/cl131/cl1005_multiobj/womd; E=$W/formal_launch/20261214T123651; V=$W/formal/root/run/EVENTS.jsonl
for i in $(seq 1 100); do
  [ -e $E/COMPLETE ] || [ -e $E/EVIDENCE_INCOMPLETE ] && { echo ENDED; break; }
  a=$(( $(date +%s) - $(stat -c %Y $V) )); [ $a -gt 900 ] && { echo "STALE $a s"; break; }
  sleep 15
done
date -Iseconds; ls $E; cat $E/EXIT 2>/dev/null
grep -oE '"event": "[^"]*"|"stage": "[^"]*"|"time": "[^"]*"' $V | paste -sd' ' | sed 's/"event"/\n"event"/g' | tail -25
echo "event age $(( $(date +%s) - $(stat -c %Y $V) )) s"; tail -6 $E/DURING.txt
tail -c 600 $E/stderr.log
