# research 11, 2026-12-23 11:5x: read-only. 08 C parent 4021607 gone and HOLD present (looks k11x1223110528, k11y). Prints the
# HOLD file's size, modification time and its first line cut to 300 characters, and the parent's exit record names if any.
# Writes nothing, stops nothing.
set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
cd /home/thsxw/MT139-CL1311-08-a01
test "$(pwd -P)" = /home/thsxw/MT139-CL1311-08-a01
date -Is
stat -c 'HOLD size=%s mtime=%y' HOLD
head -c 300 HOLD | head -1
echo
ls -1t | head -12
