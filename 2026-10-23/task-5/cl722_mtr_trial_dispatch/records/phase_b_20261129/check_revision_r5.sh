set -euo pipefail
nvidia-smi -L
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
printf '%s  %s\n' '6e10c89610138cbd53e976cd7001f2a5bea8983b344c095840ab2078c00dcd7a' 'check_phase_b_lambda_lr_r5.py' \
  '4f844dc4d0bbeea09893cea77dd27deb0a92f53e777a5742bab086be12994b7a' trial_train_r5.py | sha256sum -c -
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled
export TMPDIR="$PWD/tmp" XDG_CACHE_HOME="$PWD/cache" XDG_CONFIG_HOME="$PWD/cache" MPLCONFIGDIR="$PWD/cache"
timeout 40s /home/thsxw/cl464/venv310/bin/python -I -B check_phase_b_lambda_lr_r5.py
date -Ins
