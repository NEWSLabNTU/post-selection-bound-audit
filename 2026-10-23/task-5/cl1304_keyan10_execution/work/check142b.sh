date -Is
cd /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261007-a0001 || exit 1
ls -lt checkpoints |head -9
grep -n 'checkpoint_complete' RUN_LINEAGE.jsonl |tail -2 | cut -c1-432
tail -n 1 runs/*/timing_rank0.jsonl|grep -Eo '"(epoch|batch_idx|end_s)"[ :]+[.0-9]+'
date -Is
