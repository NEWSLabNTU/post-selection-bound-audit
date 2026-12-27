nvidia-smi -L >/dev/null
R=/tmp3/thsxw_wf/wf1206_walk_01
tail -n 12 $R/service/ex/chain.*.log
cat $R/service/ex/*.time.json
for s in 6 7 8; do echo "seed $s files $(ls $R/s2026100$s 2>/dev/null | wc -l) bytes $(du -sb $R/s2026100$s 2>/dev/null | cut -f1)"; done
ls -la --time-style=full-iso $R | cut -c1-140 | tail -n 40
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
date
