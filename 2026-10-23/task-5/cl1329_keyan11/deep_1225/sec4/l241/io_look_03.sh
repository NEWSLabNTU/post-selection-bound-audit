# Read-only (research 11, 2026-12-25): are the two whole-file hash jobs (PIDs 2406238, 2406490, now the owner's) still
# there, their I/O class and read rate over 5 s; and the thsxw processes in disk wait.  Changes nothing.
set -u
date '+DATE %F %T %z'
for P in 2406238 2406490; do
  if [ -d /proc/$P ]; then
    echo "HASH $P alive ionice=$(ionice -p $P 2>&1) etime=$(ps -o etime= -p $P) rb=$(awk '/^read_bytes/{print $2}' /proc/$P/io 2>/dev/null)"
  else
    echo "HASH $P gone"
  fi
done
sleep 5
for P in 2406238 2406490; do
  [ -d /proc/$P ] && echo "HASH $P rb_after_5s=$(awk '/^read_bytes/{print $2}' /proc/$P/io 2>/dev/null)"
done
ps -u thsxw -o pid,stat,ni,etime,comm | awk 'NR==1 || $2 ~ /D/' | head -20
date '+DATE %F %T %z'
