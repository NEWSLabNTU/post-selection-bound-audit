W=/home/thsxw/cl131/cl1005_multiobj/womd
date -Iseconds; uptime; nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader -i 0
echo "== chain"; cat $W/chain_v3.log | tail -40
echo "== recompute"; tail -4 $W/recompute_v3.log 2>/dev/null
L=$(ls -td $W/rehearsal_v3/*/ 2>/dev/null | head -1); echo "== latest case $L"; [ -n "$L" ] && tail -3 ${L}stdout.txt 2>/dev/null | cut -c1-300
echo "=== state end"
