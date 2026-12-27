#!/bin/bash
# Original executor only, after the external review and preregistration of this exact command.
set -euf -o pipefail
umask 077
set -C
test "$#" -eq 4
case "$1/$2" in
  B1/initial|B1/final08) root=/home/thsxw/dense_B1_cl1306 ;;
  B2/initial) root=/mnt/renegade/thsxw/cl1148_ctrain/dense_B2_cl1306_a02 ;;
  *) exit 70 ;;
esac
[[ "$3" =~ ^[0-9a-f]{64}$ && "$4" =~ ^[0-9a-f]{64}$ ]]
cd "$root"; test "$(pwd -P)" = "$root"
test "$(hostname)" = newslab-118-server
test "$(id -un)" = thsxw
test "$(sha256sum "package/MANIFEST.$1"|cut -d' ' -f1)" = "$3"
test "$(sha256sum "$4.json"|cut -d' ' -f1)" = "$4"
if test "$2" = final08; then
 test -f first/complete
 test "$(cat issue-initial/rc)" = 0
fi
D="issue-$2"
mkdir "$D"
date -Is > "$D/time"
printf '%s\n' "$$" "$@" > "$D/arguments"
sha256sum "/proc/$$/cmdline" > "$D/cmd"
py=/home/thsxw/cl820/cl823/venv/bin/python
rc=0
env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 "$py" -I -B -X "pycache_prefix=$root/$D/unused" "$root/package/boot.py" "$1" "$3" "$4" > "$D/private.log" 2>&1 || rc=$?
date -Is > "$D/end"
printf '%d\n' "$rc" > "$D/rc"
exit "$rc"
