nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1153 on 133, read only.
J=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/cl1153_recv_export; echo "NOW $(date -Is)"; df -B1 --output=avail,target / /mnt/p5plus; cat "$J/job.log"; ls -l --time-style=full-iso "$J/full"; cat "$J/ENDED" 2>/dev/null; tmux ls; cat /proc/loadavg
