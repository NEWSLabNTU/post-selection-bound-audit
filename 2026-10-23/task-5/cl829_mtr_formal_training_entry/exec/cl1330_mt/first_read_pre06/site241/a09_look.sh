nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1346_pre06_a01
date "+%F %T"; grep "cal1,across" console.txt | cut -c1-260; echo --; cut -c1-260 console_3.txt; echo --; grep null console.txt | cut -c1-200; uptime
