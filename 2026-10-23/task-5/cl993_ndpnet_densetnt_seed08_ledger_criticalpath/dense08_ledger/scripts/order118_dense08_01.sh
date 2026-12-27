nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# CL1017-02 section 3, read-only: which order file the DenseTNT 08 training reads, its digest, and how the run writes its
# completion receipt (for the 08 entry copy and the receipt check). Reads files only; no signal; writes nothing.
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0
echo "NOW $(date -Is)"
echo "--- launch records"; cat "$D/formal_20261008.launch.json"; echo; cat "$D/formal_supervisor.launch.json"; echo
echo "--- head of training log"; head -5 "$D/formal_20261008.log" | cut -c1-400
echo "--- seed_control.py / seed_worker.py digests"; sha256sum "$D/seed_control.py" "$D/seed_worker.py" "$D/seed_preflight.py"
echo "--- seed_worker.py"; cat -n "$D/seed_worker.py"
echo "--- seed_control.py lines naming complete/order/run/epoch"; grep -n "complete\|order\|'run'\|epoch\|checkpoint_sha256\|adam\|exit_code" "$D/seed_control.py" | cut -c1-260
echo "--- 07 receipt for format"; cat /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261007.complete.json; echo
O=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final/order_20261008.jsonl
ls -l --time-style=full-iso "$O"; sha256sum "$O"
echo "END $(date -Is)"
