#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
d="$PWD"
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
date -Is
nvidia-smi
uptime
grep '^MemAvailable:' /proc/meminfo
df -B1 --output=avail /home
sha256sum -c SHA256SUMS
mkdir synthetic
"$py" -I -B "$d/check_cl1025_blindfit.py" "$d/synthetic" synthetic
date -Is
uptime
grep '^MemAvailable:' /proc/meminfo
df -B1 --output=avail /home
mkdir full
"$py" -I -B "$d/check_cl1025_blindfit.py" "$d/full" full
date -Is
