set -euo pipefail
nvidia-smi -L
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
printf 'PHASE_B_SPECIAL_NODES_MTIME_SINCE_PREFLIGHT type size_bytes relative_path\n'
timeout 25s find . -xdev -newermt '2026-11-29T00:25:03.000000000+08:00' \
    ! -type f ! -type d -printf '%y %s %P\n' | sort -k3
date -Ins
