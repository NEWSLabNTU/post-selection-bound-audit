#!/bin/bash
set -eu
nvidia-smi --query-gpu=index,pci.bus_id --format=csv,noheader -i 1
R=/home/thsxw/cl417_exposure/ab_exit_cpu_disconnect_r2
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C=${SSH_CONNECTION:?independent SSH connection required}
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
test "$(realpath -e "$R")" = "$R"
test -O "$R"
cd "$R"
test ! -L cpu_exit_probe_r2.py
test ! -L exit_identity_r2.py
# INSERT_FROZEN_SHA_CHECK
exec env -i PATH=/usr/bin:/bin HOME="$R/home" TMPDIR="$R/tmp" CUDA_VISIBLE_DEVICES= NVIDIA_VISIBLE_DEVICES= \
  CL417_PROBE_SSH_CONNECTION="$C" /usr/bin/timeout 6s "$P" -I -B -S -u "$R/cpu_exit_probe_r2.py" --role verify
