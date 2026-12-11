# CL441 pass 4 on 243 (read-only, no files written): per-batch training scene dirs, bytes, file counts, top-level manifest SHAs.
B=/mnt/disk1/thsxw/unitraj_av2_v1
N='nice -n 19 ionice -c3'
date -Iseconds; hostname
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
for S in "$B/data/scenarionet/train-s02-batch-0001" "$B"/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-*/scenes "$B"/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-*/scenes; do
  [ -d "$S" ] || continue
  b=$($N du -sb "$S" | cut -f1); c=$($N find "$S" -type f | wc -l)
  echo "SCENES $S bytes=$b files=$c"
  for m in dataset_summary.pkl dataset_mapping.pkl production_manifest.json; do [ -f "$S/$m" ] && echo "  $(sha256sum "$S/$m")  size=$(stat -c %s "$S/$m")"; done
done
echo "--- other top-level entries in the two runtime dirs (names only)"
ls -la "$B/runtime/task_D_train_s02_continuation_v0_27" "$B/runtime/task_D_batch6_recovery_v0_5_attempt1" | head -60
echo "=== end"; date -Iseconds
