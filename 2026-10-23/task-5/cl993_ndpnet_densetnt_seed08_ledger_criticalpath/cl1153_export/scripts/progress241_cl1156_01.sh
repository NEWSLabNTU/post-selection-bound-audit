nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1156 on 241, read only.
echo "NOW $(date -Is)"; df -B1 --output=avail,target /home; W=/home/thsxw/womd_recv_v1/cl1156_work; cat "$W/job.log"; ls -l --time-style=full-iso /home/thsxw/womd_recv_v1/densetnt; cat "$W"/ENDED_* 2>/dev/null; tmux ls; cat /proc/loadavg
