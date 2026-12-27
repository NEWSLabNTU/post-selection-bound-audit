W=/home/thsxw/cl131/cl1005_multiobj/womd
date -Iseconds; nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader -i 0; free -g | sed -n 2p
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader -i 0 | while IFS=, read p m; do echo "$p $m $(ps -o user=,lstart=,args= -p $p | cut -c1-200)"; done
echo "== chain"; sed -n '/batch_effect rc/,$p' $W/chain_v4.log | cut -c1-400
echo "== child_b"; cut -c1-400 $W/child_b.log
echo "== child_b events"; grep -a 'child_\|stage' $W/rehearsal_v4_child_b/child_crashes_once/stdout.txt | tail -12 | cut -c1-260
echo "== recompute"; tail -n 3 $W/recompute_v4.log | cut -c1-400
L=$(ls -td $W/rehearsal_v4/*/ | head -1); echo "== latest case $L"; tail -n 3 ${L}stdout.txt | cut -c1-300
echo "=== state end"
