nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
# Read-only: the MTR noise queue script and its log on 133 (another session's), for the disk plan only. Reads no result file.
P=/var/tmp/thsxw_mtr_womd_reg_pkg_20261212
ls -la $P | cut -c1-160
echo "--- script"; cut -c1-260 $P/reg_queue_r1.sh | head -120
echo "--- queue.log tail"; tail -n 25 $P/queue.log | cut -c1-260
echo "--- segment sizes (MiB)"
timeout 60 nice -n 10 du -sx -B1M /var/tmp/thsxw_mtr_womd0[678]_133_curves_20261212/*/* 2>/dev/null
date -Is; df -B1 --output=avail /var/tmp | tail -1
