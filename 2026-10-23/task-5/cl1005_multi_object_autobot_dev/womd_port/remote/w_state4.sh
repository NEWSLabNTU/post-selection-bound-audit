W=/home/thsxw/cl131/cl1005_multiobj/womd
date -Iseconds; uptime; nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader -i 0; free -g | sed -n 2p
echo "== chain"; cat $W/chain_v4.log | tail -45 | cut -c1-260
echo "== free"; for s in 20261006 20261007 20261008; do tail -n 1 $W/free_v4_$s.log | cut -c1-200; done; tail -qn 1 $W/free_v4_miswire_*.log 2>/dev/null | cut -c1-200
echo "== mem max MiB per pid"; awk '{if($3>m[$2])m[$2]=$3} END{for(p in m)print p,m[p]}' $W/chain_v4.mem 2>/dev/null
echo "== debug"; tail -n 6 $W/debug4/run.log | cut -c1-500
echo "== batch"; tail -n 3 $W/batch_effect_v4.log 2>/dev/null | cut -c1-500
echo "== recompute"; tail -n 2 $W/recompute_v4.log 2>/dev/null | cut -c1-400
L=$(ls -td $W/rehearsal_v4/*/ 2>/dev/null | head -1); echo "== latest case $L"; [ -n "$L" ] && tail -n 3 ${L}stdout.txt 2>/dev/null | cut -c1-300
echo "=== state end"
