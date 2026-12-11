#!/bin/sh
set -eu
umask 077
nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1
H=/home/thsxw/cl417_exposure
R="$H/ab_cpu_retest_241_r2"
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
test -d "$H"
test -O "$H"
test "$(realpath -e "$H")" = "$H"
test -x "$P"
if [ -e "$R" ] || [ -L "$R" ]; then
  printf 'CPU_DIR_CONFLICT %s\n' "$R" >&2
  exit 4
fi
mkdir -m 700 -- "$R"
test -O "$R"
test "$(realpath -e "$R")" = "$R"
mkdir -m 700 -- "$R/home" "$R/tmp" "$R/cache" "$R/config"
# INSERT_FROZEN_PACKAGE
# Shell-only identity context for a possible read-only disposition check.
cd "$R"
sha256sum SHA256SUMS
sha256sum -c SHA256SUMS
date -Is
df -B1 --output=source,avail,target -- "$R"
findmnt -n -T "$R" -o FSTYPE,TARGET
for ns in pid mnt net user; do printf 'HOST_NS %s ' "$ns"; readlink "/proc/self/ns/$ns"; done
printf 'HOST_CGROUP '; cat /proc/self/cgroup
cat > "$R/cpu_supervisor.txt" <<CPU_SUPERVISOR
host=newslab-server-241
uid=$(id -u)
shell_pid=$$
shell_start_ticks=$(awk '{print $22}' "/proc/$$/stat")
boot_id=$(cat /proc/sys/kernel/random/boot_id)
workspace=$R
CPU_SUPERVISOR
cat "$R/cpu_supervisor.txt"
set +e
env -i PATH=/usr/bin:/bin HOME="$R/home" TMPDIR="$R/tmp" XDG_CACHE_HOME="$R/cache" \
  XDG_CONFIG_HOME="$R/config" MPLCONFIGDIR="$R/cache/matplotlib" TORCH_HOME="$R/cache/torch" \
  HF_HOME="$R/cache/huggingface" TRITON_CACHE_DIR="$R/cache/triton" CUDA_CACHE_PATH="$R/cache/cuda" \
  @PROCESS_ENV@ \
  OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 LANG=C.UTF-8 PYTHONUNBUFFERED=1 \
  /usr/bin/unshare --user --map-current-user --mount --net --pid --fork --mount-proc \
  /usr/bin/timeout 110s /bin/sh -c '
    "$1" -I -B -S "$2/site_precheck.py" || exit "$?"
    printf "CPU_PHASE regular_site\n"
    exec "$1" -B "$2/native_probe.py"
  ' cpu-retest "$P" "$R"
status=$?
printf 'NATIVE_SUBPROCESS_RC %s\n' "$status"
printf '%s\n' "$status" > "$R/cpu_exit_status.txt"
sha256sum -c SHA256SUMS
date -Is
exit "$status"
