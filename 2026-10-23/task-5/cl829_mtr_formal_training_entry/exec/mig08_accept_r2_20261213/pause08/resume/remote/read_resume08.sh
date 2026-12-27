nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# Read-only, after step B: did the resume start where epoch 1 ended?
R=/tmp3/thsxw_mtr_formal
O=$R/runs/cl829-mtr-nuplan-s20261008-a0002/runs
date -Is
tail -n 8 $R/mtr0708_resume/state_08_r2/watch.log | cut -c1-700
for f in $O/*/*.jsonl; do echo "== $f"; head -n 1 $f | cut -c1-900; done
grep -h '"kind": "parent_chain_verified"\|"kind": "rng_restored"\|"kind": "run_failed"' $O/*/run_events.jsonl | cut -c1-700
tail -n 1 $O/*/timing_rank0.jsonl | cut -c1-300
date -Is
echo READ_DONE
