#!/bin/bash
set -eu
umask 077
nvidia-smi --query-gpu=index,pci.bus_id --format=csv,noheader -i 1
H=/home/thsxw/cl417_exposure
R="$H/ab_exit_cpu_disconnect_r2"
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C=${SSH_CONNECTION:?first dedicated SSH connection required}
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
test -O "$H"
test "$(realpath -e "$H")" = "$H"
test -x "$P"
test ! -e "$R"
test ! -L "$R"
mkdir -m 700 -- "$R"
test "$(realpath -e "$R")" = "$R"
test -O "$R"
mkdir -m 700 -- "$R/home" "$R/tmp"
cd "$R"
# INSERT_FROZEN_PROBE
ulimit -f 128
test ! -e "$R/controller.log"
env -i PATH=/usr/bin:/bin HOME="$R/home" TMPDIR="$R/tmp" CUDA_VISIBLE_DEVICES= NVIDIA_VISIBLE_DEVICES= \
  CL417_PROBE_SSH_CONNECTION="$C" /usr/bin/nohup /usr/bin/setsid /usr/bin/timeout 23s \
  "$P" -I -B -S -u "$R/cpu_exit_probe_r2.py" --role controller \
  </dev/null >"$R/controller.log" 2>&1 &
printf 'CL417_PRIVATE_CONTROLLER_REQUEST %s\n' "$!"
exec env -i PATH=/usr/bin:/bin HOME="$R/home" TMPDIR="$R/tmp" CUDA_VISIBLE_DEVICES= NVIDIA_VISIBLE_DEVICES= \
  CL417_PROBE_SSH_CONNECTION="$C" "$P" -I -B -S -u "$R/cpu_exit_probe_r2.py" --role witness
