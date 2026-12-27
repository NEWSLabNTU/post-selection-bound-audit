date -Is
id -u
uptime -s
tmux -V
nvidia-smi -i 0 --query-gpu=index,uuid,driver_version,memory.free --format=csv
nvidia-smi -i 1 --query-gpu=index,uuid,driver_version,memory.free --format=csv
cd /home/thsxw/cl1286_mtr06_gpu0 || exit 2
test ! -e before_cl1310 && echo FRESH
ls -l run86.sh EXIT.txt process.lock
tail -6 pre84.sh
date -Is
