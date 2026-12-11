set -euo pipefail
nvidia-smi -L
date -Ins
root=/home/thsxw/cl722_supp04_20261129/src/unitraj
printf '%s  %s\n' c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3 "$root/datasets/base_dataset.py" \
    9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b "$root/models/mtr/MTR.py" | sha256sum -c -
nl -ba "$root/datasets/base_dataset.py" | sed -n -e '313,347p' -e '387,473p'
nl -ba "$root/models/mtr/MTR.py" | sed -n -e '44,59p' -e '799,850p'
date -Ins
