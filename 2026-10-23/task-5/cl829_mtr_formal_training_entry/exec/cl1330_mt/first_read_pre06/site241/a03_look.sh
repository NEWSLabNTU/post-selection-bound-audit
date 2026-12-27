nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1346_pre06_a01
date "+%F %T"; tail -40 console.txt; ls -la | tail -n +2 | awk '{print $5, $9}'
uptime; df -BG /home /mnt/evo | tail -2
awk '$3=="sdb"||$3=="nvme1n1"{print $3,$6,$10}' /proc/diskstats; sleep 10; awk '$3=="sdb"||$3=="nvme1n1"{print $3,$6,$10}' /proc/diskstats
