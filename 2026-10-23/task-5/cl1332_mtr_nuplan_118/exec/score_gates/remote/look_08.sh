nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# read-only: is the next 08 check waiting for card memory
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
G=$P/score_gates_r2
date -Is
tail -n 4 $P/log/checks_gpu1_s08_w2/gpu1_formal_perm_s08.out $P/log/checks_gpu1_s08_w2/gpu1_formal_perm_s08.err | cut -c1-400
cat $P/jobs/checks_gpu1_s08_w2/ORDER.txt | cut -d' ' -f1,3
ps -u "$(id -u)" -o pid,etimes,args | grep "s08_pc.py" | grep -v grep | cut -c1-140
nvidia-smi --query-compute-apps=pid,used_memory,gpu_uuid --format=csv,noheader | grep GPU-911e | awk -F, '{s+=$2} END {print NR, "processes on GPU1", s, "MiB"}'
cat $G/near_r1/run.log | grep -v SELF; ls $G/near_r1 $G/near_r1/geo; cat $G/near_r1/geo/worker_00.err | tail -n 2 | cut -c1-200
echo LOOK_DONE
