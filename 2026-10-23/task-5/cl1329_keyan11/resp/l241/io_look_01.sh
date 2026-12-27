# Read-only (research 11, 2026-12-25): why the Wayformer (pid 2896813) and DenseTNT (pid 2980142) response runs are
# slow.  Samples /proc/<pid>/io, CPU time, state, affinity and I/O class of my own two processes 20 s apart, CPU 8 load
# and /home disk activity (diskstats of sdb).  Opens no data file.  Writes nothing.
set -u
echo "STEP host $(date '+%F %T %z')"
sample() {
  for P in 2896813 2980142; do
    if [ -d /proc/$P ]; then
      R=$(awk '/^read_bytes/{print $2}' /proc/$P/io)
      S=$(awk '{print $3, $14, $15}' /proc/$P/stat)
      echo "PID $P read_bytes $R state_utime_stime $S affinity $(taskset -pc $P 2>&1 | awk -F': ' '{print $2}') ionice $(ionice -p $P 2>&1)"
    else
      echo "PID $P gone"
    fi
  done
  grep -E ' sdb$| sdb1$' /proc/diskstats
}
sample
sleep 20
echo "STEP after 20 s $(date '+%T')"
sample
echo "== CPU 8 and 11 users"
ps -eo pid,user,psr,pcpu,ni,etime,comm --sort=-pcpu | awk 'NR==1 || $3==8 || $3==11' | head -15
echo "== top I/O-heavy disk users of /home are not listed (no root); load"
cat /proc/loadavg
date '+DATE %F %T %z'
