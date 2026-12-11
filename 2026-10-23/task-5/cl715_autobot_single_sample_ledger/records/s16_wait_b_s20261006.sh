# CL715 s16 (replaces s09 for the later seeds; s09 was used once, for seed 20261007, and is kept): wait until the chain records
# "seed 20261006 compare rc=" (or a STOP / DONE line), then print that seed's records. Read-only. Adds, over s09, the owner and
# command line of each compute process on GPU0, so that the process on the card can be checked to be this chain's.
# Limit: 340 polls x 60 s = 340 min. Basis: the expected path is speed test (~6 min, limit 7,200 s) + full run (limit 1.5 x the
# extrapolation; seed 20261007 took 3:01:46 for an extrapolation of 10,808 s) + comparison (limit 3,600 s; seed 20261007 took
# 7:21); if the wait limit is reached first, the wait is re-issued (it only reads).
D=/home/thsxw/cl131/cl715_batch_shape
R=$D/b/chain.rc
S=$D/b/s20261006
date -Iseconds
i=0
while ! grep -q -E "^seed 20261006 compare rc=|STOP|^DONE" $R 2>/dev/null; do
  i=$((i+1)); [ $i -gt 340 ] && { echo "WAIT LIMIT reached (340 min)"; break; }
  sleep 60
done
date -Iseconds
cat $R
grep -E 'Elapsed|Maximum resident|Percent of CPU' $S/out/*.time 2>/dev/null
grep -v -E 'UserWarning|attn_layers|warnings.warn|t.from_numpy|actions=' $S/out/full.log 2>/dev/null | tail -2 | cut -c1-600
echo "ledger rows $(wc -l < $S/ledger/LEDGER.jsonl) shards $(ls $S/ledger/w | wc -l)"
du -sb $S/ledger 2>/dev/null
cat $S/compare/B_COMPARE.json 2>/dev/null
echo
sha256sum $S/compare/* $S/ledger/HEADER.json $S/ledger/LEDGER.jsonl 2>/dev/null
grep -v -E 'UserWarning|attn_layers|warnings.warn' $S/out/compare.log 2>/dev/null | tail -2 | cut -c1-300
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=gpu_bus_id,pid --format=csv,noheader | awk -F', ' '$1=="00000000:02:00.0"{print $2}'); do
  ps -o pid=,user=,etime=,args= -p $p | cut -c1-240
done
df -B1 /home
echo "=== end"
