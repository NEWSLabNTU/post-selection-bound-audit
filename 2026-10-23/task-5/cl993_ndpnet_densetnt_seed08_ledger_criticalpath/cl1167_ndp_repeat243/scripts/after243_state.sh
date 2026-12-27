nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
R=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; echo "NOW $(date -Is)"; grep -E "^20|^PER_WINDOW" $R/after/after.log | tail -14 | cut -c1-260
