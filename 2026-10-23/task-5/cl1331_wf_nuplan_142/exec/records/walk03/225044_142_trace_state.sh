nvidia-smi -L >/dev/null
R=/tmp3/thsxw_wf/wf1206_walk_03
date '+NOW %F %T'; tail -n 8 $R/service/ex/chain.traced.log | cut -c1-300
echo "SHARDS $(ls $R/s20261006 2>/dev/null | grep -c npz)"; ls $R/service/ex/chain.cancel 2>/dev/null
echo "TRACE $(ls $R/w5trace/forward | wc -l) files $(du -sm $R/w5trace/forward | cut -f1) MB"
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
tmux ls 2>/dev/null | grep walk03
