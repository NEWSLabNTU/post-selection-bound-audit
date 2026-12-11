set -euo pipefail
nvidia-smi -L
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
src=src/unitraj/datasets/base_dataset.py
printf '%s  %s\n' c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3 "$src" | sha256sum -c -
printf 'CL722_DEPLOYED_DATASET_SOURCE_BEGIN\n'
nl -ba "$src" | sed -n -e '139,155p' -e '308,347p' -e '373,441p' -e '545,574p' -e '639,682p' -e '810,830p'
grep -nE 'def trajectory_filter|valid_ratio|moving_distance =|is_valid_at_m|tracks_to_preidct\[k\]' "$src"
printf 'CL722_DEPLOYED_DATASET_SOURCE_END\n'
date -Ins
