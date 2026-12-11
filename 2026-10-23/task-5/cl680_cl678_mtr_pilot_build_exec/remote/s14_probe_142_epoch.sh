nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo "CLOCK $(date -Iseconds)"
C=/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json
D=/tmp3/thsxw_wf/train/formal-s20261008-v1
echo '== config max_epochs block'; sed -n 231,236p "$C" | cut -c1-200
echo "== run dir $D"; ls -la "$D" | head -40
for f in $(ls -t "$D" | head -6); do
  if [ -f "$D/$f" ]; then echo "-- epoch lines (last 3) $f"; grep -a -i -E 'epoch' "$D/$f" | tail -n 3 | cut -c1-300; fi
done
echo "CLOCK_END $(date -Iseconds)"
