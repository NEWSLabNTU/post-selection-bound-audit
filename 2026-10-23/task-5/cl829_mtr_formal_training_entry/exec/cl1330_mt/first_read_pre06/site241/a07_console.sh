nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1346_pre06_a01
date "+%F %T"; grep -v window console.txt | cut -c1-300; ls -l KEPT_06.npz; ls trial_2 2>/dev/null
ps -u "$(id -u)" -o pid=,etime=,time=,args= | grep try53 | grep -v grep | cut -c1-110 | head -9
