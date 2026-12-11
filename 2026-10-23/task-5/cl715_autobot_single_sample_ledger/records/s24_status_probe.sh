# CL715 s24 (read-only, writes nothing): status of the B chain for a progress reply. Reads only this task's dir, nvidia-smi and ps.
D=/home/thsxw/cl131/cl715_batch_shape
S=$D/b/s20261008
date -Iseconds
tail -4 $D/b/chain.rc
echo "s20261008 ledger rows $(wc -l < $S/ledger/LEDGER.jsonl 2>/dev/null) of 2915; shards $(ls $S/ledger/w 2>/dev/null | wc -l)"
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=gpu_bus_id,pid --format=csv,noheader | awk -F', ' '$1=="00000000:02:00.0"{print $2}'); do
  ps -o pid=,user=,etime=,args= -p $p | cut -c1-200
done
echo "=== end"
