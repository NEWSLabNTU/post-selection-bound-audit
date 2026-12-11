# CL441 pass 5 on 243 (read-only, no files written): SHA of scene-set manifests (dataset_summary / dataset_mapping) one level below each batch scenes dir.
B=/mnt/disk1/thsxw/unitraj_av2_v1
date -Iseconds; hostname
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
for S in "$B"/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-*/scenes "$B"/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-*/scenes; do
  echo "--- $S"; ls "$S"
  find "$S" -maxdepth 2 \( -name dataset_summary.pkl -o -name dataset_mapping.pkl \) -not -path '*/recordings/*' | sort | while read f; do echo "  $(sha256sum "$f" | cut -c1-64) size=$(stat -c %s "$f") ${f#$S/}"; done
done
echo "=== end"; date -Iseconds
