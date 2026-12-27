#!/usr/bin/env bash
set -eu
nvidia-smi
date -Is
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader,nounits); do
 ps -p "$p" -o user=,pid=,etime=,comm= || true
done
printf 'NDP08_PID_1015678\n'
ps -p 1015678 -o user=,pid=,stat=,etime=,args= || true
for d in "$HOME" /mnt/disk1 /mnt/evo; do
 if test -d "$d"; then
  df -B1 --output=source,avail,target "$d"
  if test -w "$d"; then printf 'DIR_WRITABLE %s\n' "$d"; else printf 'DIR_NOT_WRITABLE %s\n' "$d"; fi
 else
  printf 'DIR_NOT_PRESENT %s\n' "$d"
 fi
done
# Metadata only; do not import a GPU library or inspect any data root.
for py in /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python /home/thsxw/cl464/venv310/bin/python; do
 if test -x "$py"; then
  printf 'KNOWN_ENV_CANDIDATE %s\n' "$py"
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= nice -n 19 "$py" -I -B -c 'import importlib.metadata as m,sys; print(sys.version.split()[0]); print([(n,m.version(n)) for n in ("torch","numpy")])' || true
 else
  printf 'KNOWN_ENV_PATH_ABSENT %s\n' "$py"
 fi
done
