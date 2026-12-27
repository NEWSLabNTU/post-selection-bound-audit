nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read-only: per-shard check results and the job log of CL1077
J=/home/thsxw/dense_n1zero118_20261213
echo "NOW $(date -Is)"
for t in $(ls "$J/done" | grep _s); do set -- $(cat "$J/done/$t"); b=$(basename "$2"); echo "SHARD $t $b $(cat "$J/checks/$b.json" | tr -d '\n')"; echo "SQLITE $t $(stat -c %s "$2/N1_0.sqlite") RECEIPT $(cat "$2/receipt.json" | tr -d '\n')"; done
echo "== job.log"; cat "$J/job.log"
