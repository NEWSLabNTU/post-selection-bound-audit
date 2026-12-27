date -Is
hostname
uptime -s
nvidia-smi --query-gpu=index,pci.bus_id,uuid,driver_version,memory.free,temperature.gpu,power.draw --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
nvidia-smi -i 1 --query-gpu=uuid,driver_version --format=csv
cd /home/thsxw/cl1286_mtr06_gpu0 || exit 1
sha256sum EXIT.txt run.log verified_inputs.log
tail -50 run.log | grep -E 'Traceback|File |Error:|C_PROGRESS |STOP |FIRST_NEW'
cat EXIT.txt
flock -n process.lock true && echo UNLOCKED
date -Is
