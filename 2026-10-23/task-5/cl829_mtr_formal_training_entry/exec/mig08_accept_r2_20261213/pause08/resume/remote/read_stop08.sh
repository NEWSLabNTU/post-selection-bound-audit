nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# Read-only, after seed 08 has ended and BEFORE GPU0 goes to the lab: the evidence of the real stop (CL1103 supplement 01, point 2).
T=/tmp3/thsxw_cl1103_rehearsal_20261213/stop08/check_stop08.py
date -Is
tail -n 1 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl | cut -c1-200
echo "c7798b430f9d886801695f60ac29893011a8b68de1b34432219e86760600359b  $T" | sha256sum -c && nice -n 10 /usr/bin/python3 -I -S -B $T
echo "== the armed watcher"; tail -n 2 /tmp3/thsxw_mtr_formal/mtr0708_resume/state_08/watch.log | cut -c1-500
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
date -Is
echo READ_DONE
