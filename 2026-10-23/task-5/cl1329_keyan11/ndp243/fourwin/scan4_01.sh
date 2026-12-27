nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
# 243, READ-ONLY, research 11: how far my own byte scan is (bytes read by my processes).
date -Is
for p in $(pgrep -u "$(id -u)" -f 'code/tables4.py'); do awk -v p=$p '/^rchar|^read_bytes/{printf "%s %s %.2f GiB\n",p,$1,$2/1073741824}' /proc/$p/io; done
tail -2 /mnt/disk1/thsxw/k11_ndp_fourwin_20261219/chain.log; tail -1 /mnt/disk1/thsxw/k11_ndp_fourwin_20261219/tables.log | cut -c1-600
