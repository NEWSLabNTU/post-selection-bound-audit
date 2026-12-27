#!/bin/bash
# Confined launcher of the held-out multi-object forward child (from wmo_sandbox.sh of the WOMD v4 package; no sudo, no
# system setting changed).  usage: ho_sandbox.sh <cpu|gpu:INDEX> <child_config.json>
# Mounted read-only: system runtime, the conda env, the UniTraj source, code_r3, the decision-time cache, three
# checkpoints, one list of bound sources, this code directory, the child config.
# Writable: only $W/tmp (also /tmp).  NOT mounted, hence absent: the label H5, the stand-in labels, every run root, the
# ledgers, the sealed packages.  No network, all capabilities dropped, environment cleared.
set -euo pipefail
MODE="$1"; CONF="$(readlink -f "$2")"
CODE="$(cd "$(dirname "$0")" && pwd)"
W=/home/thsxw/cl131/cl1005_multiobj/heldout
ENVD=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
UNITRAJ=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
H=/home/thsxw/cl999_ho7b_decision
B=/home/thsxw/cl131
mkdir -p "$W/tmp/home"
A=(--unshare-all --new-session --die-with-parent --cap-drop ALL --clearenv
   --ro-bind /usr /usr --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/bin /bin --symlink usr/sbin /sbin
   --ro-bind /etc/ld.so.cache /etc/ld.so.cache --ro-bind /etc/passwd /etc/passwd --ro-bind /etc/group /etc/group
   --ro-bind /etc/nsswitch.conf /etc/nsswitch.conf --ro-bind /etc/localtime /etc/localtime
   --proc /proc --dev /dev --ro-bind /sys /sys
   --ro-bind "$ENVD" "$ENVD" --ro-bind "$UNITRAJ" "$UNITRAJ" --ro-bind "$H/code_r3" "$H/code_r3" --ro-bind "$H/cache" "$H/cache"
   --ro-bind "$B/formal_s20261006/code/bound_seed2.json" "$B/formal_s20261006/code/bound_seed2.json"
   --ro-bind "$CODE" "$CODE" --ro-bind "$CONF" "$CONF"
   --bind "$W/tmp" "$W/tmp" --bind "$W/tmp" /tmp --chdir "$W/tmp"
   --setenv HOME "$W/tmp/home" --setenv TMPDIR "$W/tmp" --setenv XDG_CACHE_HOME "$W/tmp/home/xdg"
   --setenv MPLCONFIGDIR "$W/tmp/home/mpl" --setenv TORCH_HOME "$W/tmp/home/torch" --setenv PATH "$ENVD/bin:/usr/bin:/bin"
   --setenv LANG C.UTF-8 --setenv PYTHONHASHSEED 0 --setenv PYTHONDONTWRITEBYTECODE 1 --setenv PYTHONNOUSERSITE 1
   --setenv USER thsxw --setenv LOGNAME thsxw)
for s in 20261006:b067089d59cd14d7d 20261007:b32f9d9371c094e85 20261008:b64f61b32ff894cdf; do
  c="$B/formal_s${s%%:*}/ckpt/epoch=100-${s##*:}.ckpt"; A+=(--ro-bind "$c" "$c")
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
exec bwrap "${A[@]}" "$ENVD/bin/python" -B "$CODE/ho_child.py" "$CONF"
