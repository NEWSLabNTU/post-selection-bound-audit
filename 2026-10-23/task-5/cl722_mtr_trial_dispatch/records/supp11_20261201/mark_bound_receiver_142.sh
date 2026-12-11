nvidia-smi -L
set -euo pipefail
date -Ins
cd /tmp3/thsxw_cl722_supp06_20261129
printf '%s  %s\n' bf8d668c03e65fa0c691bc60917b7e4c87d6273eabf7e38cde2fe0030686da6d relay_receipt_142_candidate.py | sha256sum -c -
/usr/bin/python3 -I -S -B relay_receipt_142_candidate.py mark train-s02-batch-0012 1 '{}'
date -Ins
