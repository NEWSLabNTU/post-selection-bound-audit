set -euo pipefail
nvidia-smi -L >&2
p='/home/thsxw/cl788/full01_20261130_s05/full/history_cache.tar'
test "$(stat -c %s -- "$p")" = '4564572160'
dd if="$p" bs=1M iflag=skip_bytes,count_bytes skip=3586424832 count=8388608 status=none | gzip -1 -c
