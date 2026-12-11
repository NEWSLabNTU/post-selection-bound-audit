nvidia-smi -L
set -eu
date -Ins
task=/tmp3/thsxw_cl722_mtr_trial_20261128
token=ee03feda7b3d4f06a64baf2f3703c0bb
for name in 0.h5 file_list.pkl; do
    for path in "$task/$name" "$task/.relay-$token-$name"; do
        if test -e "$path"; then stat -c 'RELAY_FILE %n bytes=%s inode=%i links=%h mtime=%y' -- "$path"
        else printf 'RELAY_FILE_ABSENT %s\n' "$path"; fi
    done
done
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader
date -Ins
