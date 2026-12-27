nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# Read-only: the results of the CL1103 rehearsal, and that the trainings still run.
W=/tmp3/thsxw_cl1103_rehearsal_20261213
date -Is
sha256sum $W/rehearsal_02.txt $W/cpu_2_6_6.txt
echo "== rehearsal"; cat $W/rehearsal_02.txt
echo "== cpu"; cat $W/cpu_2_6_6.txt
echo "== left running"; pgrep -af cl1103_rehearsal || echo none
du -sh $W
tail -n 1 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl | cut -c1-200
ls -la /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/ | tail -n 12
date -Is
echo READ_DONE
