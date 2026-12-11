N=/home/thsxw/cl131/cl298_womd_port
date -Ins; uptime; ls $N; tail -3 $N/dry_b.stderr
for i in $(seq 1 40); do
  M=$(pgrep -u thsxw -f "cl298_b.py dry" | head -50)
  T=0; R=0; C=0
  for p in $M; do s=$(awk '/^Pss:/{print $2}' /proc/$p/smaps_rollup 2>/dev/null); r=$(awk '/^Rss:/{print $2}' /proc/$p/smaps_rollup 2>/dev/null); [ -n "$s" ] && { T=$((T+s)); R=$((R+r)); C=$((C+1)); }; done
  echo "$(date +%T) procs=$C pss_total_kB=$T rss_sum_kB=$R"
  [ -f $N/dry_b.rc ] && break
  sleep 15
done
