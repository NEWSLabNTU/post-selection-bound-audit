nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read-only: state of both cause runs, host memory now, kernel and system messages around 2026-12-24 08:40:29
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
date -Is; uptime; id -nG
echo "== run logs"; for s in s07 s06; do echo "-- $s"; cat $P/cause_full_$s/RUN.log; ls -la --time-style=full-iso $P/cause_full_$s | awk '{print $5, $6, $7, $9}' | tail -n +4; done
echo "== err of 06"; for f in $P/cause_full_s06/PART_01.*.err $P/cause_full_s06/PART_01.*.out; do echo "-- $f"; tail -n 5 "$f" | cut -c1-300; done
echo "== mine now"; ps -u thsxw -o pid,ppid,stat,lstart,etime,rss,vsz,args --sort=-rss | grep -E 'cause|diag_full|run\.sh|PID' | grep -v grep | cut -c1-220
echo "== largest now, whole host"; ps -eo user,pid,ppid,lstart,rss,comm --sort=-rss | head -n 26
echo "== memory now"; free -m; cat /proc/meminfo | head -n 30; swapon --show 2>/dev/null
echo "== oom counters"; grep -E 'oom_kill|pgmajfault|allocstall' /proc/vmstat
CG=$(cut -d: -f3 /proc/self/cgroup | tail -n 1); echo "cgroup $CG"
C=/sys/fs/cgroup$CG; while [ "$C" != /sys/fs/cgroup ] && [ "$C" != / ]; do echo "$C"; for k in memory.events memory.max memory.high memory.current memory.peak memory.swap.max; do [ -r $C/$k ] && echo "  $k $(tr '\n' ' ' < $C/$k)"; done; C=$(dirname "$C"); done
echo "== dmesg"; dmesg -T 2>&1 | grep -iE 'oom|out of memory|killed process|memory cgroup' | tail -n 40 | cut -c1-400; dmesg -T 2>&1 | tail -n 3 | cut -c1-200
echo "== journal kernel"; journalctl -k --since '2026-12-24 07:20' --no-pager 2>&1 | tail -n 160 | cut -c1-300
echo "== journal around"; journalctl --since '2026-12-24 08:38' --until '2026-12-24 08:44' --no-pager 2>&1 | tail -n 200 | cut -c1-300
echo "== files"; ls -la /var/log/kern.log /var/log/syslog /var/log/sysstat /var/log/sa /var/log/atop 2>&1 | tail -n 40
echo "== oom daemons"; ps -eo pid,args | grep -iE 'earlyoom|oomd|nohang' | grep -v grep
echo READ_DONE
