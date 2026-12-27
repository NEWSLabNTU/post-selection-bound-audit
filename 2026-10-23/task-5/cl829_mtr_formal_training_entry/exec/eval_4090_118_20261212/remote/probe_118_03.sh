nvidia-smi --query-gpu=index,uuid,name,memory.used,memory.total,utilization.gpu,driver_version --format=csv,noheader
# read only: both cards, free space, my tree, lab drive
date -Is; uptime; nproc; free -g | head -2
for g in 0 1; do nvidia-smi -i $g --query-compute-apps=pid,used_memory,process_name --format=csv,noheader; done
df -B1 /home/thsxw /home/thsxw/labdrive_home 2>/dev/null
ls /home/thsxw/mtr_eval_118_20261212
(cd /home/thsxw/mtr_eval_118_20261212 && sha256sum -c SUMS.sha256 | grep -vc ': OK$')
ls -la /home/thsxw/labdrive_home/mtr_formal/nuplan
tmux ls 2>/dev/null
echo PROBE3_DONE
