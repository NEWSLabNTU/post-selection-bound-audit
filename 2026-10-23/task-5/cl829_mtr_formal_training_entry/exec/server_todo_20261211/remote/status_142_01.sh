nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
date +%Y-%m-%dT%H:%M:%S%:z
for s in 20261006 20261007 20261008; do
  echo "== WF WOMD $s"
  for r in /tmp3/thsxw_wf/womd_v1/train/womd-s$s-v1/runs/*/; do
    test -d "$r" || continue
    echo "RUN $r"
    tail -n 1 "$r/step_log_rank0.jsonl" 2>/dev/null | cut -c1-200
    ls "$r"/run_end_record.json 2>/dev/null
  done
done
echo "== MTR nuPlan waiter (last 2 log rows)"
tail -n 2 /tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_cl1008/state/waiter.log | cut -c1-300
test -e /tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_cl1008/state/called && echo CALLED_MARKER_PRESENT || echo CALLED_MARKER_ABSENT
pgrep -af waiter_tp_cl1008 | cut -c1-160
echo "== MTR nuPlan run dirs"
ls -1 /tmp3/thsxw_mtr_formal/runs/
echo STATUS_142_DONE
