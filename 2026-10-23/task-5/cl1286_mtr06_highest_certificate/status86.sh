set -eu
date -Is
cd /home/thsxw/cl1286_mtr06_gpu0
nvidia-smi -i 0 --query-gpu=uuid,memory.free,utilization.gpu --format=csv
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv
if test -s /home/thsxw/cl1284_mtr06_gpu0/EXIT.txt; then tail -6 /home/thsxw/cl1284_mtr06_gpu0/run.log; cat /home/thsxw/cl1284_mtr06_gpu0/EXIT.txt; else tail -1 /home/thsxw/cl1284_mtr06_gpu0/run.log; fi
if test -s verified_inputs.log; then tail -1 verified_inputs.log; fi
grep -E '^(WAIT_F|F_READBACK_BOUND|ENTER_C|DOWNSTREAM_C_FIRST|C_PROGRESS 1 |ORIGINAL_SAMPLE|INTERRUPTED|STOP )' run.log || :
tail -10 run.log
if test -f EXIT.txt; then cat EXIT.txt; fi
