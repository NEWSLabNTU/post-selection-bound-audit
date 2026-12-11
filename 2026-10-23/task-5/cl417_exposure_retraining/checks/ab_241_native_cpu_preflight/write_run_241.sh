#!/bin/sh
set -eu
umask 077
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free,memory.total --format=csv,noheader,nounits -i 1
H=/home/thsxw/cl417_exposure
R="$H/ab_cpu_preflight_241_r2"
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
test -d "$H"
test -O "$H"
test "$(realpath -e "$H")" = "$H"
test -x "$P"
test ! -e "$R"
test ! -L "$R"
mkdir -m 700 -- "$R"
test -O "$R"
test "$(realpath -e "$R")" = "$R"
mkdir -m 700 -- "$R/home" "$R/tmp" "$R/cache" "$R/config"
# INSERT_FROZEN_PACKAGE
cd "$R"
sha256sum SHA256SUMS
sha256sum -c SHA256SUMS
date -Is
df -B1 --output=source,avail,target -- "$R"
findmnt -n -T "$R" -o FSTYPE,TARGET
for ns in pid mnt net user; do printf 'HOST_NS %s ' "$ns"; readlink "/proc/self/ns/$ns"; done
printf 'HOST_CGROUP '; cat /proc/self/cgroup
set +e
env -i PATH=/usr/bin:/bin HOME="$R/home" TMPDIR="$R/tmp" XDG_CACHE_HOME="$R/cache" \
  XDG_CONFIG_HOME="$R/config" MPLCONFIGDIR="$R/cache/matplotlib" TORCH_HOME="$R/cache/torch" \
  HF_HOME="$R/cache/huggingface" TRITON_CACHE_DIR="$R/cache/triton" CUDA_CACHE_PATH="$R/cache/cuda" \
  CUDA_VISIBLE_DEVICES= NVIDIA_VISIBLE_DEVICES= HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 \
  OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 LANG=C.UTF-8 \
  /usr/bin/unshare --user --map-current-user --mount --net --pid --fork --mount-proc \
  /usr/bin/timeout 110s "$P" -B -S -u "$R/native_probe.py"
status=$?
printf 'NATIVE_SUBPROCESS_RC %s\n' "$status"
date -Is
exit "$status"
