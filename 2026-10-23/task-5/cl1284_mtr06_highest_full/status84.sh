set -eu
date -Is
nvidia-smi -i 0 --query-gpu=uuid,memory.free,utilization.gpu --format=csv
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv
cd /home/thsxw/cl1284_mtr06_gpu0
head -n 1 run.log
grep -E '^(HIGH |LEDGER_PROGRESS formal 1/)' run.log || :
tail -9 run.log
if test -f EXIT.txt;then cat EXIT.txt;fi
