nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# Read-only poll of the DenseTNT 08 training on 118 (dense08_ledger/tools/wait08.py). No signal, no write.
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0
echo "NOW $(date -Is)"
echo "PIDS $(ps -o pid= -p 704273,704281 | tr -s ' \n' ' ')"
echo "LAST_EPOCH $(grep '"epoch"' "$D/formal_20261008.log" | tail -1 | cut -c1-200)"
if test -e "$D/formal_20261008.complete.json"; then echo "COMPLETE_JSON $(tr -d '\n' < "$D/formal_20261008.complete.json")"; else echo "COMPLETE_JSON absent"; fi
