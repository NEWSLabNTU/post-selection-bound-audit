set -euo pipefail
nvidia-smi -L
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
df -B1 --output=avail,target .
printf 'PHASE_B_REGULAR_FILES_MTIME_SINCE_PREFLIGHT size_bytes relative_path\n'
timeout 25s find . -xdev -type f -newermt '2026-11-29T00:25:03.000000000+08:00' -printf '%s %P\n' | sort -k2
printf 'PHASE_B_DIRECTORY_MTIME_SINCE_PREFLIGHT relative_path\n'
timeout 25s find . -xdev -type d -newermt '2026-11-29T00:25:03.000000000+08:00' -printf '%P\n' | sort
date -Ins
