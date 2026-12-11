# CL715 step 1 (dispatch section 2): read-only on 241. nvidia-smi first; GPU processes and owners; the three seeds' formal dev
# ledgers (HEADER.json full text, LEDGER.jsonl rows, shard files), checkpoints, run scripts, deployed tool digests; the input cache;
# df of the partitions. Writes nothing on 241.
nvidia-smi
date -Iseconds
echo "== gpus"
nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.free,utilization.gpu --format=csv,noheader
echo "== compute apps"
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
nvidia-smi --query-compute-apps=pid --format=csv,noheader | while read p; do ps -o pid=,user=,etime=,args= -p $p | cut -c1-220; done
echo "== end compute apps"
B=/home/thsxw/cl131
for s in 20261006 20261007 20261008; do
  D=$B/formal_s$s
  echo "==== seed $s ($D)"
  ls -la $D 2>&1 | head -40
  echo "-- ledger dir"
  ls -la $D/ledger 2>&1 | head -8
  echo "-- HEADER.json"
  cat $D/ledger/HEADER.json 2>&1; echo
  sha256sum $D/ledger/HEADER.json $D/ledger/LEDGER.jsonl 2>&1
  echo "ledger_rows $(wc -l < $D/ledger/LEDGER.jsonl) shard_files $(ls $D/ledger/w | wc -l)"
  du -sb $D/ledger 2>&1
  echo "-- ckpt"
  ls -la $D/ckpt 2>&1
  sha256sum $D/ckpt/*.ckpt 2>&1
  echo "-- run scripts in the seed dir"
  ls -la $D/*.sh 2>&1
  test -f $D/ledger_run.sh && { sha256sum $D/ledger_run.sh; cat $D/ledger_run.sh; }
  echo "-- out dir listing"
  ls $D/out 2>&1 | head -40
  echo "-- deployed code"
  ls $D/code 2>&1 | head -30
  test -d $D/code/cl131 && sha256sum $D/code/cl131/*.py 2>&1
  test -f $D/code/bound_seed2.json && sha256sum $D/code/bound_seed2.json
done
echo "==== cache"
C=$B/formal_s20261007/cache_v2
sha256sum $C/HEADER.json $C/WINDOWS.jsonl 2>&1
echo "cache_rows $(wc -l < $C/WINDOWS.jsonl)"
ls $C | head -10
du -sb $C 2>&1
echo "==== df"
df -B1 /home /mnt/evo
date -Iseconds
echo "=== end"
