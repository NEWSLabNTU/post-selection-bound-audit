set -eu
date -Is
cd /home/thsxw/cl1282_mtr06_gpu0
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
head -1 run.log
grep -E '^(READY|TIMED|CELL|FINISHED|LAYOUT)' run.log | tail -5 | cut -c1-165
tail -4 run.log | cut -c1-175
if test -f EXIT.txt; then cat EXIT.txt; fi
