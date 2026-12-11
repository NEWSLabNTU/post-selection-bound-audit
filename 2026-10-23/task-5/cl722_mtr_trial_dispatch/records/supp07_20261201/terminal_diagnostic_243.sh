nvidia-smi -L
set -euo pipefail
date -Ins
cd /mnt/disk1/thsxw/cl722_supp06_20261129
rg -N '^SUPP06_BUILD_(START|COMPLETE) ' build.log
