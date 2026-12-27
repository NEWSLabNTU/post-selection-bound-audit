nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1156 on 133, read only: did the deploy script do anything?
echo "NOW $(date -Is) $(hostname)"; ls -la /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/ 2>&1 | head -20
ls -la /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay/cl1156_work 2>&1
cat /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay/cl1156_work/job.log 2>&1; tmux ls; grep labdrive /proc/mounts; echo "END $(date -Is)"
