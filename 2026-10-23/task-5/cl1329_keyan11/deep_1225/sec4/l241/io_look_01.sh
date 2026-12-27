# Read-only look at the I/O progress of research 11's two runs on 241 (research 11, 2026-12-25): /proc io counters,
# state and wait channel of the section-4 run (PID 2993384) and the B-ledger response run (PID 2296165), twice 10 s
# apart, plus the disk scheduler and the busiest readers' counts (no file contents).
set -u
date '+DATE %F %T %z'
for N in 1 2; do
  for P in 2993384 2296165; do
    if [ -r /proc/$P/io ]; then
      echo "P $P $(awk '/^(rchar|read_bytes)/{printf "%s=%s ", $1, $2}' /proc/$P/io) state=$(awk '/^State/{print $2}' /proc/$P/status) wchan=$(cat /proc/$P/wchan 2>/dev/null)"
    else
      echo "P $P gone"
    fi
  done
  [ $N -eq 1 ] && sleep 10
done
cat /proc/loadavg
grep -E '^ *(sd|nvme)' /proc/diskstats | awk '{print "DISK", $3, "reads", $4, "inflight", $12}' | head -8
date '+DATE %F %T %z'
