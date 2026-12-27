nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only
date -Is; J=/home/thsxw/dense_checks118_20261214; grep " STEP \| MISMATCH \| JOB_END " $J/job.log | grep -v ptu | cut -c1-170; ps -u thsxw -o etimes,pcpu,args | grep kd_in_memory | grep -v grep | cut -c1-150 | awk '{print $1, $2, $NF, $0}' | cut -c1-60; tail -3 /home/thsxw/dense_main118_20261214/job.log | cut -c1-150; ls /home/thsxw/dense_main118_20261214/done | grep -c _s; df -B1 --output=avail / | tail -1
