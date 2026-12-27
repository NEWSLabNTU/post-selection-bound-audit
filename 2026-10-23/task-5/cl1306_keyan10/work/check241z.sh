date -Is
nvidia-smi --query-gpu=index,uuid,name,memory.free,memory.used,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
free -b
df -B1 /home /mnt/evo
cd /home/thsxw/cl1286_mtr06_gpu0 || exit 1
if test -s /home/thsxw/cl1284_mtr06_gpu0/EXIT.txt; then tail -6 /home/thsxw/cl1284_mtr06_gpu0/run.log; cat /home/thsxw/cl1284_mtr06_gpu0/EXIT.txt; else tail -1 /home/thsxw/cl1284_mtr06_gpu0/run.log; fi
grep -nE '^(F_READBACK_BOUND|ENTER_C|DOWNSTREAM_C_FIRST|C_PROGRESS|C_END|C_VERIFIED|INTERRUPTED|STOP )' run.log |cut -c1-285
if test -f EXIT.txt;then cat EXIT.txt;fi
ls -1 commits | grep -Ec '^[0-9]{4}\.json$'
nvidia-smi -i 0 --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
ps -p 3892119,2004004 -o pid,comm,etime,stat
date -Is
