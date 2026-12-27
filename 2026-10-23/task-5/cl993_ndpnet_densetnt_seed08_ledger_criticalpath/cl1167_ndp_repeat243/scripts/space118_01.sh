nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read only on 118: space, the reusable CL1077 folder, sessions
date -Is; df -B1 --output=avail,size,target / /mnt/renegade; nproc; cat /proc/loadavg; tmux ls 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
Z=/home/thsxw/dense_n1zero118_20261213; ls -la $Z $Z/code $Z/entry $Z/rows | cut -c1-140; du -sb $Z /home/thsxw/cl1147_118_abd 2>/dev/null; tail -2 $Z/job.log | cut -c1-200; tail -2 /home/thsxw/cl1148_ctrain/full.log
ls -la /home/thsxw/dense_s0pre118_20261213/runs/s0_0*/ | cut -c1-140
