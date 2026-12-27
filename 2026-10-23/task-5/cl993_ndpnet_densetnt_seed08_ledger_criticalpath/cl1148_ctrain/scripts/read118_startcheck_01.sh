nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: the two start-check logs, the sizes of what the run wrote, the trial folder the check compares with
date -Is; J=/home/thsxw/cl1148_ctrain; O=/mnt/renegade/thsxw/cl1148_ctrain; for f in $J/logs_full/start_check_*.log $J/logs_full/start_check_*.err $J/logs_full/start_forward_ndpnet*.log $J/logs_full/start_forward_ndpnet*.err; do echo "== $f"; tail -c 3000 $f; done
du -sb $O/*/ $O/full_v1/* ; ls -la $O $O/start_01 $O/start_01/* | head -60; tail -4 $J/full.log; df -B1 --output=avail,target / /mnt/renegade
