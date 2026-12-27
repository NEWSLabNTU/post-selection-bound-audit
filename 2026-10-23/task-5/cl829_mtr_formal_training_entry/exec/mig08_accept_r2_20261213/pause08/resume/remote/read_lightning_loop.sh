nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# read only: the Lightning source 142 trains with (where the loader iterator is made), today's acceptance resume arm, progress of 08
P=/home/thsxw/cl464/venv310/lib/python3.10/site-packages
date -Is
cat $P/pytorch_lightning-*.dist-info/METADATA 2>/dev/null | grep -m1 "^Version"
sha256sum $P/pytorch_lightning/loops/fit_loop.py $P/pytorch_lightning/loops/training_epoch_loop.py $P/pytorch_lightning/loops/fetchers.py
grep -n "iter(" $P/pytorch_lightning/loops/fit_loop.py $P/pytorch_lightning/loops/training_epoch_loop.py
echo "== fit_loop setup_data end"; grep -n "creates the iterator inside the fetcher" -B6 -A4 $P/pytorch_lightning/loops/fit_loop.py
echo "== epoch loop on_run_start"; grep -n "def on_run_start" -A14 $P/pytorch_lightning/loops/training_epoch_loop.py
echo "== trainer order"; grep -n "_restore_modules_and_callbacks\|restore_training_state\|resume_start\|_run_stage()" $P/pytorch_lightning/trainer/trainer.py
A=/tmp3/thsxw_mtr_formal/mig08_acceptance_20261213
echo "== acceptance resume"; cat $A/state/resume.stdout; echo; python3 -c "pass" 2>/dev/null; grep -o '"load_num_workers": *{[^}]*}' $A/ref_c/s2_bound.json | head -2
sha256sum $A/state/resume.stdout $A/ref_c/s2_bound.json
tail -n 1 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl
date -Is
