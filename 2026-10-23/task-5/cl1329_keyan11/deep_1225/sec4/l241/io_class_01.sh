# Research 11, 2026-12-25: move research 11's own two runs on 241 from the idle I/O class to best-effort level 7 (the
# lowest best-effort level), because /home (sdb, rotational, mq-deadline) is 100% busy with another best-effort reader and
# idle-class reads get about 26-130 KB/s (io_look_01, io_look_02).  Each PID is changed only if its command line names
# research 11's own program path.  CPU nice stays 19.  Touches no other process; stops nothing; deletes nothing.
set -u
date '+DATE %F %T %z'
for PAIR in "2993384 /home/thsxw/cl1329_sec4_01/deep_sec4_01.py" "2296165 /home/thsxw/cl1329_resp_dt_b02/resp_dt_b_02.py"; do
  P=${PAIR%% *}
  WANT=${PAIR#* }
  if [ ! -r /proc/$P/cmdline ]; then echo "SKIP $P gone"; continue; fi
  CMD=$(tr '\0' ' ' < /proc/$P/cmdline)
  OWN=$(stat -c %U /proc/$P)
  case "$CMD" in
    *"$WANT"*) if [ "$OWN" = thsxw ]; then
                 ionice -c2 -n7 -p $P && echo "SET $P best-effort 7 now=$(ionice -p $P 2>&1)"
               else echo "SKIP $P owner $OWN"; fi;;
    *) echo "SKIP $P command line does not name $WANT";;
  esac
done
sleep 10
for P in 2993384 2296165; do
  [ -r /proc/$P/io ] && echo "P $P read_bytes=$(awk '/^read_bytes/{print $2}' /proc/$P/io) state=$(awk '/^State/{print $2}' /proc/$P/status)"
done
date '+DATE %F %T %z'
