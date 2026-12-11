set -euo pipefail
nvidia-smi -L
date -Ins
src=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/mtr
for x in "$src"/ops/attention/setup.py "$src"/ops/knn/setup.py /usr/local/cuda-12.8/bin/nvcc /usr/local/cuda-12.9/bin/nvcc /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/nvcc; do
    if [[ -f "$x" ]]; then stat --format='SUPP04_TOOL %n %s %u' "$x"; fi
done
printf 'SUPP04_TOSHIBA_OWNER_FILES\n'
find /mnt/toshiba -xdev -mindepth 1 -maxdepth 1 -uid "$(id -u)" -type f -size +256M -printf '%s %p\n'
printf 'SUPP04_TOSHIBA_TARGET_PERMISSIONS\n'
stat --format='%n %a %u' /mnt/toshiba
date -Ins
