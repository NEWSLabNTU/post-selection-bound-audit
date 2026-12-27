nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1346_pre06_a01
date "+%F %T"; ls -la --time-style=full-iso | cut -c1-140; wc -l console.txt; grep -v '^[A-Za-z0-9+/=]\{70,\}$' console.txt | tail -n 45 | cut -c1-420
tmux -L cl1346a01 ls 2>&1 | head -2
ls /mnt/evo/thsxw/cl1346_pre06_b01/run/*/root/admin/ | grep 'HOLD\|PRELABEL\|EXIT\|HANDED'
