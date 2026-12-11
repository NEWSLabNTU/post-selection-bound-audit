set -euo pipefail
nvidia-smi -L
date -Ins
cd /mnt/disk1/thsxw/cl722_supp04_20261129
for path in record_digests.jsonl lzf768/0.h5 lzf256/0.h5 sample1024/0.h5 sample1024/file_list.pkl repack_result.json; do
    if [[ -f "$path" ]]; then stat -c 'SUPP04_REPACK_STATUS %n %s %y' "$path"; fi
done
pgrep -u "$(id -u)" -af '^/[^ ]+/python[^ ]* -B supp04_repack_20261129.py$' || true
