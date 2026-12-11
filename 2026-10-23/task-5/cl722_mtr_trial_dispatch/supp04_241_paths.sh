set -euo pipefail
nvidia-smi -L
date -Ins
printf 'SUPP04_241_NAMED_TRAIN_ARTIFACTS\n'
for x in /home/thsxw/cl417_evo_relocated/womd_train/cache_v2/training-00008/0.h5 /mnt/evo/thsxw/womd_train/converted_v2/00008 /mnt/toshiba/thsxw; do
    if [[ -e "$x" ]]; then stat --format='%n %F %s %u' "$x"; fi
done
for x in /mnt/toshiba/thsxw /mnt/toshiba/thsxw/womd_train; do
    if [[ -d "$x" ]]; then find "$x" -mindepth 1 -maxdepth 1 \( -iname '*train*' -o -iname '*cache*' -o -iname '*.tar' -o -iname '*.h5' \) -printf 'SUPP04_TOSHIBA %y %s %p\n'; fi
done
printf 'SUPP04_NAMED_RUNTIME\n'
for x in /home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008 /home/thsxw/unitraj_formal /home/thsxw/cl211 /usr/local/cuda/bin/nvcc; do
    if [[ -e "$x" ]]; then stat --format='%n %F %u' "$x"; fi
done
printf 'SUPP04_TRAINING_SHARD_STORAGE\n'
du -sb /mnt/evo/thsxw/womd_train/converted_v2/00008
date -Ins
