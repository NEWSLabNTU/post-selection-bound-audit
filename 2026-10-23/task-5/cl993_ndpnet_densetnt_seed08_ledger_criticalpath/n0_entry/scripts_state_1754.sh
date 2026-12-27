nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'
M=/home/thsxw/dense_main118_20261214; JC=/home/thsxw/dense_checks118_20261214; N2=/home/thsxw/dense_n2zero118_20261214
echo MAIN; tail -n 5 $M/job.log 2>/dev/null | cut -c1-200; ls $M | head -30
echo CHECKS; tail -n 5 $JC/round03/job.log | cut -c1-200; grep -c 'rc=0' $JC/round03/job.log; grep -c MISMATCH $JC/round03/job.log; cat $JC/round03/WORKERS
echo N2; tail -n 4 $N2/job.log | cut -c1-200
df -B1 --output=avail,target / /mnt/renegade
