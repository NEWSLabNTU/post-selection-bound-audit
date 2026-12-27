nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: free space, who writes, state of the main ledger, the checks and the waiting zero N2
date -Is; df -h / /mnt/renegade /home/thsxw/labdrive_home 2>/dev/null; df -B1 --output=avail / /mnt/renegade | tail -2; free -g | sed -n 2p
M=/home/thsxw/dense_main118_20261214; JC=/home/thsxw/dense_checks118_20261214; tail -3 $M/job.log | cut -c1-220; ls $M/done | grep -c _s; tail -3 $JC/round03/job.log | cut -c1-220; tail -2 /home/thsxw/dense_n2zero118_20261214/job.log | cut -c1-160
du -sh $M $JC /home/thsxw/dense_n1zero118_20261213 /home/thsxw/dense_n2zero118_20261214 2>/dev/null; ls -d /mnt/renegade/*/ ; ps -eo pid,user,pcpu,etime,args --sort=-pcpu | grep -v "^ *[0-9]* thsxw" | head -6 | cut -c1-170
