nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1156 on 241, read only: Python, free bytes of /home, the landing root, the relay folder on the share, tmux sessions, load.
echo "NOW $(date -Is) $(hostname)"; command -v python3; python3 --version; df -B1 --output=source,avail,target /home /home/thsxw/labdrive_home
ls -ld /home/thsxw/womd_recv_v1 2>&1; ls -ld /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203 /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay 2>&1
grep labdrive_home /proc/mounts; tmux ls; cat /proc/loadavg; nproc; echo "END $(date -Is)"
