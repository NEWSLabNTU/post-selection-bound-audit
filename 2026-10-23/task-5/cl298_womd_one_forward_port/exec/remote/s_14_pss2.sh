N=/home/thsxw/cl131/cl298_womd_port
MAXT=0; MAXR=0; MAXC=0; MAXP=0
for i in $(seq 1 200); do
  M=$(pgrep -u thsxw -f "cl298_b.py dry")
  T=0; R=0; C=0; P=0
  for p in $M; do s=$(awk '/^Pss:/{print $2}' /proc/$p/smaps_rollup 2>/dev/null); r=$(awk '/^Rss:/{print $2}' /proc/$p/smaps_rollup 2>/dev/null); [ -n "$s" ] && { T=$((T+s)); R=$((R+r)); C=$((C+1)); [ $r -gt $P ] && P=$r; }; done
  [ $T -gt $MAXT ] && { MAXT=$T; MAXR=$R; MAXC=$C; MAXP=$P; }
  [ -f $N/dry_b.rc ] && break
  sleep 10
done
date -Ins; echo "peak pss_total_kB=$MAXT rss_sum_kB=$MAXR procs=$MAXC max_single_rss_kB=$MAXP"
echo "dry rc: $(cat $N/dry_b.rc 2>/dev/null)"; tail -4 $N/dry_b.stderr; grep -E "Elapsed|Maximum resident" $N/dry_b.time
python3 -c "import json;d=json.load(open('$N/dry_b/B_CHECK_s20261006.json'));print('passed',d['passed'],'det',d['perturbations_detected'],'self',d['self']['passed']);print(json.dumps(d['stats']['seconds']))" 2>&1
