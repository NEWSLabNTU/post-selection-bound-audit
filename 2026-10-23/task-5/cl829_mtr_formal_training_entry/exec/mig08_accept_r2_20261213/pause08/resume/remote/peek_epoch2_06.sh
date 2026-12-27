nvidia-smi --query-gpu=index,memory.used --format=csv
# Read-only: how the batch log numbers the first lines of epoch 2 (seed 06, finished).
F=$(ls /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/*/timing_rank0.jsonl)
sed -n '1p;11029,11031p' $F | cut -c1-200
echo PEEK_DONE
