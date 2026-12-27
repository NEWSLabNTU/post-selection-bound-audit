nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read only: where the accepted Wayformer history cache and its full index are on 241
ls -d /home/thsxw/cl788* /mnt/evo/thsxw/cl788* 2>/dev/null
for r in /home/thsxw/cl788*; do find "$r" -maxdepth 4 -name INDEX.json 2>/dev/null; find "$r" -maxdepth 4 -name 'history_cache*' 2>/dev/null; done | sort -u | head -20
echo PROBE2_DONE
