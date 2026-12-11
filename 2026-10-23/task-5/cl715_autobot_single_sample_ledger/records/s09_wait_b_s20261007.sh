# CL715 s09: wait until the chain records "seed 20261007 compare rc=" (or a STOP / DONE line), then print that seed's records.
# Read-only. Limit: 340 polls x 60 s = 340 min. Basis: full-run limit 16,212 s (1.5 x 10,808 s extrapolated for seed 20261007) +
# comparison limit 3,600 s = 330 min, + 10 min margin; for the later seeds the speed test (<= 7,200 s) precedes and the wait is
# simply re-issued.
D=/home/thsxw/cl131/cl715_batch_shape
R=$D/b/chain.rc
S=$D/b/s20261007
i=0
while ! grep -q -E "^seed 20261007 compare rc=|STOP|^DONE" $R 2>/dev/null; do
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
sha256sum $S/compare/* $S/ledger/HEADER.json $S/ledger/LEDGER.jsonl 2>/dev/null
grep -v -E 'UserWarning|attn_layers|warnings.warn' $S/out/compare.log 2>/dev/null | tail -2 | cut -c1-300
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
df -B1 /home
echo "=== end"
