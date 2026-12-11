# CL580 review R5-1: read-only confirmation (note 02 A) that /proc/PID/status of our own daemon shows voluntary and nonvoluntary context
# switches, and how they move while it sleeps.  Our own v3.1 daemon only; prints only; no signal.
for p in $(pgrep -u thsxw -f '[f]ormal_daemon_v3_1[.]py'); do
  for i in 1 2 3; do
    echo "PID $p state=$(awk '{print $3}' /proc/$p/stat) $(grep -E '^(voluntary|nonvoluntary)_ctxt_switches' /proc/$p/status | tr '\t\n' '  ')"
    sleep 2
  done
done
echo "NOW $(date -Iseconds)"
echo END_CTXT
