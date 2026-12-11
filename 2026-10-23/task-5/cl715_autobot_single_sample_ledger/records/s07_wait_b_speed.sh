# CL715 s07: wait for the detached B speed test (seed 20261007, first 50 windows) and print its records (read-only).
# Limit: 130 polls x 60 s = 130 min. Basis: run_speed.sh has a 7200 s timeout + 10 min margin.
S=/home/thsxw/cl131/cl715_batch_shape/b/s20261007
i=0
while ! grep -q '^speed50 rc=' $S/out/b.rc 2>/dev/null; do
  i=$((i+1)); [ $i -gt 130 ] && { echo "WAIT LIMIT reached (130 min); speed test still running"; break; }
  sleep 60
done
date -Iseconds
cat $S/out/b.rc
grep -E 'Elapsed|Maximum resident|Percent of CPU' $S/out/speed50.time
grep -v -E 'UserWarning|attn_layers|warnings.warn|t.from_numpy' $S/out/speed50.log | tail -3 | cut -c1-600
cat $S/ledger/HEADER.json; echo
sha256sum $S/ledger/HEADER.json $S/ledger/LEDGER.jsonl
echo "rows $(wc -l < $S/ledger/LEDGER.jsonl) shards $(ls $S/ledger/w | wc -l)"
awk -F'"n_actions": ' '{split($2,a,","); s+=a[1]} END {print "ledger_actions", s}' $S/ledger/LEDGER.jsonl
du -sb $S/ledger
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
df -B1 /home
echo "=== end"
