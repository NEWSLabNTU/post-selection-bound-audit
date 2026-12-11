# CL772 s34 (read-only, writes nothing, launches nothing): supplement 02 section 2 step 1 — no card was free at step 1 (#152,
# 21:38:33): wait for a card with no compute process of anyone, looking every 10 minutes, for at most 6 hours (the dispatch's
# limit). Each look prints the time and each card's compute processes with owners. Ends at the first look that finds a free card
# and prints its bus id, or after 37 looks (0 h to 6 h) with "NO FREE CARD IN 6 H". The rebuild itself is started separately.
for i in $(seq 0 36); do
  [ $i -gt 0 ] && sleep 600
  echo "==== look $i $(date -Iseconds)"
  nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
  for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid=,user=,etime=,args= -p $p | cut -c1-140; done
  for bus in 00000000:02:00.0 00000000:04:00.0; do
    n=$(nvidia-smi --query-compute-apps=gpu_bus_id --format=csv,noheader | grep -c "$bus")
    if [ "$n" -eq 0 ]; then echo "FREE CARD $bus at $(date -Iseconds)"; echo "=== end"; exit 0; fi
  done
done
echo "NO FREE CARD IN 6 H $(date -Iseconds)"
echo "=== end"
