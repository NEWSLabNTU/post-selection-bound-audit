set -eu
root=/home/thsxw/cl131/cl965_apply_entry/stage1_r2
test "$(cat "$root/R2_RC")" = 3
cat "$root/private/rehearsal_error.txt"
