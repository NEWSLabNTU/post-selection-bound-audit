nvidia-smi --query-gpu=index,memory.used --format=csv
# Read-only, lowest disk priority: do the two copies of seed 06's epoch-40 checkpoint have the registered digest?
date -Is
F=epoch=040-bbb2dada56e554676.ckpt
nice -n 19 ionice -c 3 sha256sum /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/checkpoints/$F
nice -n 19 ionice -c 3 sha256sum /home/thsxw/labdrive_home/mtr_formal/nuplan/20261006/$F.replica
tail -n 1 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl | cut -c1-160
date -Is
echo READ_DONE
