# Research 11, 2026-12-25: progress of research 11's own section-2 pass (deep_dt_b_02.py led chunks) by bytes read
# (/proc/PID/io), elapsed time and CPU state.  Prints no value derived from the streams or the records.  Read-only.
set -u
echo "STEP host $(date '+%F %T %z')"
for P in $(pgrep -u thsxw -f '/home/thsxw/cl1329_deep_1225/sec2/deep_dt_b_02.py'); do
  A=$(tr '\0' ' ' < /proc/$P/cmdline | cut -c1-160)
  R=$(awk '/^read_bytes/{print $2}' /proc/$P/io 2>/dev/null)
  C=$(awk '/^rchar/{print $2}' /proc/$P/io 2>/dev/null)
  echo "LED $P read_bytes=$R rchar=$C $(ps -o etime=,stat=,psr=,rss= -p $P) [$A]"
done
date '+DATE %F %T %z'
