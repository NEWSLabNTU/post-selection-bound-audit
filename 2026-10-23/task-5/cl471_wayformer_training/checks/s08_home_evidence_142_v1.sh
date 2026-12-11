# CL471 /home alarm of 2026-11-22 22:32: read-only evidence on 142. Writes nothing.
# Of other accounts it reads only what ps and a listing of the top of /home show: account, pid, state, wait channel, command name (no arguments), directory time.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "compute processes: [$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)]"
echo "NOW $(date -Iseconds)"
echo "AVAIL /home $(df -B1 --output=avail /home | tail -1 | tr -d ' ')"
echo "### file systems our paths use"
df -B1 --output=source,target,size,avail / /tmp /home /tmp3
df -i --output=source,target,iavail /home
echo "### ours in /home"
echo "OUR_HOME_ALL $(du -sB1 /home/thsxw 2>/dev/null | cut -f1)"
echo "our files in /home changed since 20:30:"
find /home/thsxw -xdev -type f -newermt '2026-11-22 20:30:00' -printf '%TT %s %p\n' 2>/dev/null | sort | tail -30
echo "our descriptors open for writing in /home:"
for p in $(pgrep -u thsxw); do
  for f in /proc/$p/fd/*; do
    t=$(readlink "$f" 2>/dev/null) || continue
    case "$t" in /home/*) ;; *) continue;; esac
    fl=$(awk '/^flags:/{print $2}' "/proc/$p/fdinfo/${f##*/}" 2>/dev/null)
    case "$fl" in *1|*2) echo "pid=$p flags=$fl $t";; esac
  done
done
echo "END_OPEN_FOR_WRITING"
echo "our repack: pids [$(pgrep -u thsxw -f '[r]epack_daemon.sh' | tr '\n' ' ')] ok_markers $(ls /tmp3/thsxw_wf/repack/markers/*.ok 2>/dev/null | wc -l) xfer_markers $(ls /tmp3/thsxw_wf/xfer/markers/*.verified 2>/dev/null | wc -l)"
ls /tmp3/thsxw_wf/repack/markers | tail -3
echo "### top of /home, newest first"
ls -ldt --time-style=long-iso /home/*
echo "### processes by CPU (names only)"
ps -eo user:20,pid,stat,wchan:28,etime,pcpu,rss,comm --sort=-pcpu | head -25
echo "### 12 samples, 5 s apart: space, sda sectors written, processes in D state"
for i in 1 2 3 4 5 6 7 8 9 10 11 12; do
  echo "SAMPLE $i $(date -Iseconds) home_avail=$(df -B1 --output=avail /home | tail -1 | tr -d ' ') sda_sectors_written=$(awk '$3=="sda"{print $10}' /proc/diskstats)"
  ps -eo user:20,pid,stat,wchan:28,etime,comm | awk '$3 ~ /^D/ && $1 != "root"{print "  " $0}' | head -20
  sleep 5
done
echo "NOW_END $(date -Iseconds)"
echo "AVAIL_END /home $(df -B1 --output=avail /home | tail -1 | tr -d ' ')"
echo "END_HOME_EVIDENCE"
