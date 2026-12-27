nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
# Read-only: the one-hour lines of the launch chain, the rate file, the MTR shared queue's last lines, free space.
grep -E ' (SECOND_READING|WRITE_OUTPUT|RATE_1H_WRITTEN|EXIT) ' /var/tmp/thsxw_dense08_root_20261211/server_waiter/chain133_real.log | cut -c1-700
cat /var/tmp/thsxw_dense08_root_20261211/RATE_1H.json; echo
tail -n 6 /var/tmp/thsxw_mtr_womd_share_pkg_20261212/queue.log | cut -c1-220
date -Is; df -B1 --output=avail /var/tmp | tail -1
