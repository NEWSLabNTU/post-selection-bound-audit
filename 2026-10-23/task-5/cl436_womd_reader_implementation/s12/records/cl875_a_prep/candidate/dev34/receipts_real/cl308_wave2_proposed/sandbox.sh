#!/bin/bash
# CL308 confined worker launcher (ruling 4: unprivileged namespace via bubblewrap; no sudo, no system setting changed).
#   sandbox.sh cpu|gpu:<GPU-UUID> <python args...>
# Read-only binds: system runtime (/usr, minimal /etc), the conda env, the UniTraj source, the CL131 tools package,
# the scorer (2 files), the WOMD history-only cache directory, the two formal ledger directories, the two final
# checkpoints, the two training configs, and this task's code.  Read-write: only $T/work (also mounted on /tmp).
# No network (all namespaces unshared), all capabilities dropped, environment cleared.
set -euo pipefail
T=/home/thsxw/cl131/cl308_womd_noise_w1
MODE="$1"; shift
ENVD=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
UNITRAJ=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
TOOLS=/home/thsxw/cl131/formal_s20261008/code/cl131
SCORER=/home/thsxw/cl131/cl151_scoring/cl100_f3_scorer
CACHE=/mnt/evo/thsxw/womd_eval/formal_v1/cache
LEDGER=/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3
TRAIN=/home/thsxw/womd_training/cl213/restart_v2
CK6=$TRAIN/womd-s20261006-v2/runtime/womd-s20261006-v2/checkpoints/epoch=100-bff8acaf18c8744c3.ckpt
CK7=$TRAIN/womd-s20261007-v2/runtime/womd-s20261007-v2/checkpoints/epoch=100-b5e9a8c4932ad491c.ckpt
CF6=$TRAIN/womd-s20261006-v2/configs/womd-s20261006-v2.json
CF7=$TRAIN/womd-s20261007-v2/configs/womd-s20261007-v2.json
LEDGER8=/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008
CK8=$TRAIN/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints/epoch=100-b84282ba2af3d479d.ckpt
CF8=$TRAIN/womd-s20261008-v2/configs/womd-s20261008-v2.json
A=(--unshare-all --new-session --die-with-parent --cap-drop ALL --clearenv
   --ro-bind /usr /usr --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/bin /bin --symlink usr/sbin /sbin
   --ro-bind /etc/ld.so.cache /etc/ld.so.cache --ro-bind /etc/passwd /etc/passwd --ro-bind /etc/group /etc/group
   --ro-bind /etc/nsswitch.conf /etc/nsswitch.conf --ro-bind /etc/localtime /etc/localtime
   --proc /proc --dev /dev --ro-bind /sys /sys
   --ro-bind "$ENVD" "$ENVD" --ro-bind "$UNITRAJ" "$UNITRAJ" --ro-bind "$TOOLS" "$TOOLS"
   --ro-bind "$SCORER/ego_scorer.py" "$SCORER/ego_scorer.py"
   --ro-bind "$SCORER/reference_predictors.py" "$SCORER/reference_predictors.py"
   --ro-bind "$CACHE" "$CACHE"
   --ro-bind "$LEDGER/ledger_20261006" "$LEDGER/ledger_20261006" --ro-bind "$LEDGER/ledger_20261007" "$LEDGER/ledger_20261007"
   --ro-bind "$CK6" "$CK6" --ro-bind "$CK7" "$CK7" --ro-bind "$CF6" "$CF6" --ro-bind "$CF7" "$CF7"
   --ro-bind "$LEDGER8" "$LEDGER/ledger_20261008"
   --ro-bind "$CK8" "$CK8" --ro-bind "$CF8" "$CF8"
   --ro-bind "$T/code" "$T/code" --bind "$T/work" "$T/work" --bind "$T/work/tmp" /tmp
   --chdir "$T/work"
   --setenv HOME "$T/work/home" --setenv TMPDIR "$T/work/tmp" --setenv XDG_CACHE_HOME "$T/work/home/xdg"
   --setenv MPLCONFIGDIR "$T/work/home/mpl" --setenv TORCH_HOME "$T/work/home/torch" --setenv PATH "$ENVD/bin:/usr/bin:/bin"
   --setenv LANG C.UTF-8 --setenv PYTHONHASHSEED 0 --setenv PYTHONDONTWRITEBYTECODE 1
   --setenv OMP_NUM_THREADS 1 --setenv MKL_NUM_THREADS 1 --setenv OPENBLAS_NUM_THREADS 1 --setenv NUMEXPR_NUM_THREADS 1
   --setenv VECLIB_MAXIMUM_THREADS 1 --setenv CL308_SANDBOX bwrap
   --setenv USER thsxw --setenv LOGNAME thsxw --setenv TORCHINDUCTOR_CACHE_DIR "$T/work/home/torchinductor")
if [ "$MODE" = cpu ]; then
  A+=(--setenv CUDA_VISIBLE_DEVICES "")
else
  UUID="${MODE#gpu:}"
  for d in /dev/nvidiactl /dev/nvidia-uvm /dev/nvidia-uvm-tools /dev/nvidia-modeset /dev/nvidia0 /dev/nvidia1; do
    [ -e "$d" ] && A+=(--dev-bind "$d" "$d")
  done
  A+=(--setenv CUDA_DEVICE_ORDER PCI_BUS_ID --setenv CUDA_VISIBLE_DEVICES "$UUID" --setenv CUBLAS_WORKSPACE_CONFIG ":4096:8")
fi
exec bwrap "${A[@]}" "$ENVD/bin/python" "$@"
