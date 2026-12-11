# CL715 s27 (read-only): wait until the relaunch of seed 20261008 (s26) records "seed 20261008 compare rc=" or DONE in
# b/resume_s20261008.rc, then print its records (as s16 does for the chain). Reads only this task's dir, nvidia-smi and ps.
# Limit: 600 polls x 60 s = 600 min. Basis: s26 sets the resume limit to 1.5 x its extrapolation; at the shared-GPU rate seen at
# 23:05 (about a quarter of the unshared rate) the remaining ~1,300 windows extrapolate to roughly 7-8 h; if this wait ends first it
# is re-issued (it only reads).
D=/home/thsxw/cl131/cl715_batch_shape
R=$D/b/resume_s20261008.rc
S=$D/b/s20261008
date -Iseconds
i=0
while ! grep -q -E "^seed 20261008 compare rc=|^DONE" $R 2>/dev/null; do
  i=$((i+1)); [ $i -gt 600 ] && { echo "WAIT LIMIT reached (600 min)"; break; }
  sleep 60
done
date -Iseconds
cat $R
grep -E 'Elapsed|Maximum resident|Percent of CPU' $S/out/full_resume.time $S/out/compare.time 2>/dev/null
grep -v -E 'UserWarning|attn_layers|warnings.warn|t.from_numpy|actions=' $S/out/full_resume.log 2>/dev/null | tail -2 | cut -c1-600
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
