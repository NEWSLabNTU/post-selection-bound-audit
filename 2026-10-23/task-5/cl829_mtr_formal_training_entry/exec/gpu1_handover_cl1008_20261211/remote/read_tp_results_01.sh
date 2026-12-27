nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
date +%Y-%m-%dT%H:%M:%S%:z
O=/tmp3/thsxw_mtr_formal/throughput06_20261206/run_a1
sha256sum "$O/SUMMARY.json" "$O/READBACK_TP.json" "$O/S4_FUTURE_CHECK.json" "$O/EVENTS.jsonl" "$O/EVAL_CONFIG.json"
echo "== SUMMARY.json"
cat "$O/SUMMARY.json"; echo
echo "== READBACK_TP.json"
cat "$O/READBACK_TP.json"; echo
echo "== S4_FUTURE_CHECK.json"
cat "$O/S4_FUTURE_CHECK.json"; echo
echo "== EVAL_CONFIG.json"
cat "$O/EVAL_CONFIG.json"; echo
echo "== GPU1 process command"
for p in $(nvidia-smi -i GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe --query-compute-apps=pid --format=csv,noheader); do tr '\0' ' ' < /proc/$p/cmdline | cut -c1-240; echo; done
echo READ_TP_RESULTS_DONE
