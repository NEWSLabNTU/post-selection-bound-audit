# CL715 s04: wait for the detached A run to finish, then print its records (read-only).
# Limit: 100 polls x 60 s = 100 min. Basis: run_a.sh gives each of the three seeds a 1800 s timeout (90 min in all) + 10 min margin.
D=/home/thsxw/cl131/cl715_batch_shape
i=0
while ! grep -q '^DONE' $D/out/a.rc 2>/dev/null; do
  i=$((i+1)); [ $i -gt 100 ] && { echo "WAIT LIMIT reached (100 min); A still running"; break; }
  sleep 60
done
date -Iseconds
cat $D/out/a.rc
for s in 20261007 20261006 20261008; do
  echo "== seed $s"
  grep -E 'Elapsed|Maximum resident' $D/out/a_s$s.time 2>/dev/null
  grep -v -E 'UserWarning|attn_layers|warnings.warn' $D/out/a_s$s.log 2>/dev/null | tail -4 | cut -c1-3000
  sha256sum $D/out/a_s$s.json 2>/dev/null
done
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
echo "=== end"
