set -eu
root=/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry
for name in R2_START_UTC R2_END_UTC R2_RC R2_PASS; do
    if test -f "$root/$name"; then printf '%s ' "$name"; cat "$root/$name"; fi
done
