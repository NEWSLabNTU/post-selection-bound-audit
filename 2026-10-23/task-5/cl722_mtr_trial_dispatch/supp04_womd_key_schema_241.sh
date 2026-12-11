set -euo pipefail
nvidia-smi -L
date -Ins
cd /home/thsxw/cl722_supp04_20261129
printf '%s  %s\n' c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3 src/unitraj/datasets/base_dataset.py | sha256sum -c -
nl -ba src/unitraj/datasets/base_dataset.py | sed -n '111,153p'
date -Ins
