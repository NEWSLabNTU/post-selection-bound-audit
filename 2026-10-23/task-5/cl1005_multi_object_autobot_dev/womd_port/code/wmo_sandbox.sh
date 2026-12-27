#!/bin/bash
# Confined launcher of the WOMD multi-object forward child (derived from the CL308 sandbox.sh; no sudo, no system
# setting changed).  usage: wmo_sandbox.sh <cpu|gpu:INDEX-or-UUID> <child_config.json>
# Mounted read-only: system runtime, the conda env, the UniTraj source, the cl131 tools package, the history-only cache,
# three checkpoints, three training configs, four CL250 binding files, this code directory, the child config.
# Writable: only $W/tmp (also /tmp).  NOT mounted, hence absent: the converted scenarios (futures), the causal-label file,
# the stand-in truth, every run root, the ledgers.  No network, all capabilities dropped, environment cleared.
set -euo pipefail
MODE="$1"; CONF="$(readlink -f "$2")"
CODE="$(cd "$(dirname "$0")" && pwd)"
W=/home/thsxw/cl131/cl1005_multiobj/womd
ENVD=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
UNITRAJ=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
TOOLS=/home/thsxw/cl131/formal_s20261008/code/cl131
EV=/mnt/evo/thsxw/womd_eval/formal_v1
TRAIN=/home/thsxw/womd_training/cl213/restart_v2
CORES=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/cl298          # two pure modules cl1005_core imports
mkdir -p "$W/tmp/home"
A=(--unshare-all --new-session --die-with-parent --cap-drop ALL --clearenv
   --ro-bind /usr /usr --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/bin /bin --symlink usr/sbin /sbin
   --ro-bind /etc/ld.so.cache /etc/ld.so.cache --ro-bind /etc/passwd /etc/passwd --ro-bind /etc/group /etc/group
   --ro-bind /etc/nsswitch.conf /etc/nsswitch.conf --ro-bind /etc/localtime /etc/localtime
   --proc /proc --dev /dev --ro-bind /sys /sys
   --ro-bind "$ENVD" "$ENVD" --ro-bind "$UNITRAJ" "$UNITRAJ" --ro-bind "$TOOLS" "$TOOLS"
   --ro-bind "$EV/cache" "$EV/cache"
   --ro-bind "$EV/phase_b_r3/B0_READY.json" "$EV/phase_b_r3/B0_READY.json"
   --ro-bind "$EV/phase_b_s3/B0_READY.json" "$EV/phase_b_s3/B0_READY.json"
   --ro-bind "$EV/CONFIG_DIFF_CL250.json" "$EV/CONFIG_DIFF_CL250.json"
   --ro-bind "$EV/phase_b_s3/CONFIG_BIND_20261008.json" "$EV/phase_b_s3/CONFIG_BIND_20261008.json"
   --ro-bind "$CODE" "$CODE" --ro-bind "$CONF" "$CONF"
   --ro-bind "$CORES/cl240_core.py" /wmo_lib/cl240_core.py --ro-bind "$CORES/cl243_core.py" /wmo_lib/cl243_core.py --setenv PYTHONPATH /wmo_lib
   --bind "$W/tmp" "$W/tmp" --bind "$W/tmp" /tmp --chdir "$W/tmp"
   --setenv HOME "$W/tmp/home" --setenv TMPDIR "$W/tmp" --setenv XDG_CACHE_HOME "$W/tmp/home/xdg"
   --setenv MPLCONFIGDIR "$W/tmp/home/mpl" --setenv TORCH_HOME "$W/tmp/home/torch" --setenv PATH "$ENVD/bin:/usr/bin:/bin"
   --setenv LANG C.UTF-8 --setenv PYTHONHASHSEED 0 --setenv PYTHONDONTWRITEBYTECODE 1 --setenv PYTHONNOUSERSITE 1
   --setenv USER thsxw --setenv LOGNAME thsxw --setenv WMO_SANDBOX bwrap)
for s in 20261006:bff8acaf18c8744c3 20261007:b5e9a8c4932ad491c 20261008:b84282ba2af3d479d; do
  d="$TRAIN/womd-s${s%%:*}-v2"
  c="$d/runtime/womd-s${s%%:*}-v2/checkpoints/epoch=100-${s##*:}.ckpt"; j="$d/configs/womd-s${s%%:*}-v2.json"
  A+=(--ro-bind "$c" "$c" --ro-bind "$j" "$j")
done
if [ "$MODE" = cpu ]; then
  A+=(--setenv CUDA_VISIBLE_DEVICES "" --setenv OMP_NUM_THREADS 4 --setenv MKL_NUM_THREADS 4 --setenv OPENBLAS_NUM_THREADS 4)
else
  for d in /dev/nvidiactl /dev/nvidia-uvm /dev/nvidia-uvm-tools /dev/nvidia-modeset /dev/nvidia0 /dev/nvidia1; do
    [ -e "$d" ] && A+=(--dev-bind "$d" "$d")
  done
  A+=(--setenv CUDA_DEVICE_ORDER PCI_BUS_ID --setenv CUDA_VISIBLE_DEVICES "${MODE#gpu:}" --setenv CUBLAS_WORKSPACE_CONFIG ":4096:8"
      --setenv OMP_NUM_THREADS 1 --setenv MKL_NUM_THREADS 1 --setenv OPENBLAS_NUM_THREADS 1)
fi
exec bwrap "${A[@]}" "$ENVD/bin/python" -B "$CODE/wmo_child.py" "$CONF"
