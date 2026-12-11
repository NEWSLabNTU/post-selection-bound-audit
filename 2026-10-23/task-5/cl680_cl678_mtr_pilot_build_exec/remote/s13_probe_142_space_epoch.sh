nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo "CLOCK $(date -Iseconds)"
echo '== df /tmp3'
df -B1 /tmp3; df -h /tmp3
B=/tmp3/thsxw_wf/formal_v3_2
C=$B/configs/formal-s20261008-v1.json
echo '== config path fields'
grep -n -E '"/tmp3|epoch' "$C" | cut -c1-200
echo '== names with 20261008 under formal_v3_2 (depth 3)'
find "$B" -maxdepth 3 -name '*20261008*' | head -20
for d in $(find "$B" -maxdepth 3 -type d -name '*20261008*' | head -5); do
  echo "== dir $d"; ls -la "$d" | head -30
  for f in $(ls -t "$d" | grep -E '\.(log|jsonl|txt|csv)$' | head -3); do
    echo "-- tail epoch lines $d/$f"; grep -i -E 'epoch' "$d/$f" | tail -n 3 | cut -c1-300
  done
done
echo "CLOCK_END $(date -Iseconds)"
