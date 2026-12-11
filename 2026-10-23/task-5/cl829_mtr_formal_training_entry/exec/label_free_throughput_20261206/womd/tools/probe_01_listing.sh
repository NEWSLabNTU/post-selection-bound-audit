set -u
# CL829 WOMD label-free throughput, prep probe 01: read-only listing of the named inputs,
# package and environment. No writes, no signals, nothing left running.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
date -Iseconds
df -B1 /home/thsxw/mtr_formal_241 /mnt/evo/thsxw
echo '== cache'
ls -la --time-style=full-iso /mnt/evo/thsxw/womd_eval/formal_v1/cache/
echo '== cache WINDOWS.jsonl first 2 lines'
head -n 2 /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl | cut -c1-800
echo '== eval_history_map'
ls -la --time-style=full-iso /home/thsxw/cl722_supp06_20261129/ /home/thsxw/cl722_supp06_20261129/eval_history_map/
echo '== eval_build_receipt'
cat /home/thsxw/cl722_supp06_20261129/eval_history_map/eval_build_receipt.json
echo
echo '== task root'
ls -la --time-style=full-iso /home/thsxw/mtr_formal_241/
echo '== package'
ls -la --time-style=full-iso /home/thsxw/mtr_formal_241/evo_nas_cuda_recovery10/ /home/thsxw/mtr_formal_241/evo_nas_cuda_recovery10/entry_evo/
echo '== cl870 env'
ls -la --time-style=full-iso /home/thsxw/cl870_mtr_5090_short/ /home/thsxw/cl870_mtr_5090_short/src/unitraj/models/mtr/
echo '== a0010 output'
ls -la --time-style=full-iso /home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0010/ /home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0010/checkpoints/
echo PROBE01_END
