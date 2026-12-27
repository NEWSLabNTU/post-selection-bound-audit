# Engineering fix (research 11, 2026-12-25): my own two response runs on 241 are starved in the idle I/O class
# (io_look_01, ssh #11538: both in state D, 0.8 and 1.3 MB/s, CPU time flat).  Moves only these two processes of mine
# (Wayformer pid 2896813, DenseTNT pid 2980142; command lines checked first) to best-effort, lowest level (-c2 -n7), the
# same class the formal rejoin used (stage2.template.sh).  No process is stopped, no file is touched, numerics unchanged.
# Then samples /proc/<pid>/io 30 s apart.
set -u
echo "STEP host $(date '+%F %T %z')"
ok=1
for P in 2896813 2980142; do
  C=$(tr '\0' ' ' < /proc/$P/cmdline 2>/dev/null)
  U=$(stat -c %U /proc/$P 2>/dev/null)
  case "$C" in
    *"/home/thsxw/cl1329_resp_r02/resp_run.py Wayformer"*|*"/home/thsxw/cl1329_resp_dt01/resp_dt.py"*) ;;
    *) echo "STOP pid $P is not my run: $C"; ok=0 ;;
  esac
  if [ "$U" != "thsxw" ]; then echo "STOP pid $P owner $U"; ok=0; fi
done
if [ $ok -ne 1 ]; then exit 3; fi
for P in 2896813 2980142; do
  ionice -c2 -n7 -p $P
  echo "PID $P ionice now $(ionice -p $P 2>&1)"
done
for P in 2896813 2980142; do echo "PID $P read_bytes $(awk '/^read_bytes/{print $2}' /proc/$P/io) state $(awk '{print $3}' /proc/$P/stat)"; done
sleep 30
echo "STEP after 30 s $(date '+%T')"
for P in 2896813 2980142; do echo "PID $P read_bytes $(awk '/^read_bytes/{print $2}' /proc/$P/io) state $(awk '{print $3, $14}' /proc/$P/stat)"; done
cat /sys/block/sdb/queue/scheduler 2>&1
date '+DATE %F %T %z'
