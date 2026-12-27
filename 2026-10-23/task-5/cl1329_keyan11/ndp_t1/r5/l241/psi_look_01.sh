# Read-only (research 11, 2026-12-24): after r06 was stopped for S5 (01:55:54), what the kernel recorded about the
# minutes before: pressure stall averages (cpu, memory, io; avg300 covers about 01:53-01:58), the reclaim, compaction and
# major-fault counters, each S5 lane's state, major faults and CPU share over 10 s, and per-core busy of S5's cores 0, 1, 3
# over the same 10 s, plus the busiest processes now.  Starts, stops and writes nothing.
set -u
S5=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
date '+PSI %F %T %z'
for f in cpu memory io; do echo "PRESSURE $f $(tr '\n' ' ' < /proc/pressure/$f 2>/dev/null)"; done
grep -E '^(pgmajfault|pgscan_kswapd|pgscan_direct|pgsteal_kswapd|pgsteal_direct|allocstall_normal|allocstall_movable|compact_stall|compact_fail|compact_success|thp_fault_alloc|thp_collapse_alloc|pswpin|pswpout) ' /proc/vmstat | tr '\n' ' '; echo
lane() { for p in $(pgrep -f "$S5/code/entry5.py"); do echo "$p $(awk '{print $3, $12, $14+$15, $39}' /proc/$p/stat 2>/dev/null)"; done | sort; }
core() { grep -E '^cpu(0|1|3) ' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9, $6}'; }
LA="$(lane)"; CA="$(core)"; sleep 10; LB="$(lane)"; CB="$(core)"
HZ=$(getconf CLK_TCK)
join <(echo "$LA") <(echo "$LB") | awk -v hz="$HZ" '{printf "LANE pid=%s state=%s/%s majflt_total=%s majflt_10s=%d share=%.3f core=%s\n", $1, $2, $6, $7, $7-$3, ($8-$4)/hz/10, $9}'
paste -d' ' <(echo "$CA") <(echo "$CB") | awk '{d=$7-$3; printf "CORE %s busy=%.3f iowait=%.3f\n", $1, (d>0 ? 1-($6-$2)/d : 0), (d>0 ? ($8-$4)/d : 0)}'
ps -eo pid,user,psr,ni,stat,pcpu,etime,comm --sort=-pcpu | head -14
echo "LOAD $(cat /proc/loadavg)"
free -m | head -3
date '+DATE %F %T %z'
