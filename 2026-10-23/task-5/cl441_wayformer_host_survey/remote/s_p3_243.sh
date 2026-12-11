# CL441 pass 3 on 243 (read-only, no files written): locate ScenarioNet training scene sets (dataset_summary.pkl). Names only.
B=/mnt/disk1/thsxw/unitraj_av2_v1
N='nice -n 19 ionice -c3'
date -Iseconds; hostname
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
echo "=== dataset_summary.pkl locations under B (maxdepth 8, pruned; h5, env, raw, extracted skipped)"
L=$($N find "$B" -maxdepth 8 \( -iname '*confirm*' -o -iname '*seal*' -o -iname '*truth*' -o -iname '*womd*' -o -iname '*waymo*' -o -path "$B/data/h5" -o -path "$B/data/h5_trainorder" -o -path "$B/env" -o -path "$B/data/raw" -o -path "$B/data/extracted" \) -prune -o -name dataset_summary.pkl -print 2>/dev/null)
echo "$L" | grep -c .
echo "--- count by grandparent dir"
echo "$L" | grep . | sed 's#/dataset_summary.pkl$##' | xargs -r -n1 dirname | sort | uniq -c | head -60
echo "=== dirs named train-s02-batch-* outside data/h5* (maxdepth 6)"
$N find "$B" -maxdepth 6 \( -iname '*confirm*' -o -iname '*seal*' -o -iname '*truth*' -o -iname '*womd*' -o -iname '*waymo*' -o -path "$B/data/h5" -o -path "$B/data/h5_trainorder" -o -path "$B/env" \) -prune -o -type d -name 'train-s02-batch-*' -print 2>/dev/null | sort | head -80
echo "=== end"; date -Iseconds
