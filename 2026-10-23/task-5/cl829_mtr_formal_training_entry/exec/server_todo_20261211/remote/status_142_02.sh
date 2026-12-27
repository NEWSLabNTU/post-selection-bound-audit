nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
date +%Y-%m-%dT%H:%M:%S%:z
for s in 20261006 20261007 20261008; do
  echo "== WF WOMD $s"
  for r in /tmp3/thsxw_wf/womd_v1/train/womd-s$s-v1/runs/*/; do
    test -d "$r" || continue
    echo "RUN $r"
    tail -n 1 "$r/step_log_rank0.jsonl" 2>/dev/null | cut -c1-120
    ls -la --time-style=+%Y-%m-%dT%H:%M:%S "$r" | grep -i "run_start\|run_end_record\|step_log" | cut -c1-200
  done
done
echo STATUS_142_02_DONE
