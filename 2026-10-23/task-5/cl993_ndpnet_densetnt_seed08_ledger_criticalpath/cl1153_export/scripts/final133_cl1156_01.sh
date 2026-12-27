nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1156 on 133, read only: the relay log, free space, the originals still in place.
N=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay; S=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/cl1153_recv_export; echo "NOW $(date -Is)"; df -B1 --output=avail,target /mnt/p5plus /home; ls -la $S $N $N/cl1156_work; echo "== job.log"; cat $N/cl1156_work/job.log; tmux ls
