nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1156 on 133, read only.
echo "NOW $(date -Is)"; df -B1 --output=avail,target /home; W=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay/cl1156_work; cat "$W/job.log"; ls -l --time-style=full-iso /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay; cat "$W"/ENDED_* 2>/dev/null; tmux ls; cat /proc/loadavg
