# CL715 s25 (read-only, writes nothing): after s24 showed another user's compute process on GPU0 next to this task's ledger build.
# Prints: last LEDGER row (keys and counts only, cut), last progress lines of full.log, shard file times (first/last), GPU use per
# card, and the start time of each GPU0 compute process. Reads only this task's dir, nvidia-smi and ps.
D=/home/thsxw/cl131/cl715_batch_shape
S=$D/b/s20261008
date -Iseconds
tail -1 $S/ledger/LEDGER.jsonl | cut -c1-400
echo
grep -v -E 'UserWarning|attn_layers|warnings.warn|t.from_numpy' $S/out/full.log 2>/dev/null | tail -3 | cut -c1-400
echo "==== shard mtimes: oldest written in this run, newest, and counts per 30 min"
ls -l --time-style=+%Y-%m-%dT%H:%M $S/ledger/w | awk 'NR>1{print $6}' | cut -c1-15 | sort | uniq -c | tail -12
nvidia-smi --query-gpu=index,pci.bus_id,utilization.gpu,memory.used,memory.total --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=gpu_bus_id,pid --format=csv,noheader | awk -F', ' '$1=="00000000:02:00.0"{print $2}'); do
  ps -o pid=,user=,lstart=,etime= -p $p
done
echo "=== end"
