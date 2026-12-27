#!/bin/bash
set -euf -o pipefail
umask 077
ulimit -c 0
set -C
test "$#" -eq 4
case "$2" in DT-B1-CL1322-07-a01|DT-B1-CL1322-08-a01) ;; *) exit 70;; esac
case "$1" in PLAN) D=admit;; B1) D=issue;; *) exit 71;; esac
root=/mnt/renegade/thsxw/$2
[[ "$3" =~ ^[0-9a-f]{64}$ && "$4" =~ ^[0-9a-f]{64}$ ]]
cd "$root"; test "$(pwd -P)" = "$root"
test "$(hostname)" = newslab-118-server
test "$(id -un)" = thsxw
test "$(sha256sum package/MANIFEST.B1 | cut -d' ' -f1)" = "$3"
if test "$1" = B1; then
  test "$(sha256sum "$4.json"|cut -d' ' -f1)" = "$4"
  test "$(cat admit/rc)" = 0
fi
mkdir "$D"
date -Is > "$D/start"
printf '%s\n' "$$" "$@" > "$D/arguments"
sha256sum "/proc/$$/cmdline" > "$D/cmd"
py=/home/thsxw/cl820/cl823/venv/bin/python
rc=0
env -i PATH=/usr/bin:/bin HOME="$root/$D" TMPDIR="$root/$D" LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 "$py" -I -B -X "pycache_prefix=$root/$D/unused" "$root/package/boot.py" "$1" "$3" "$4" > "$D/private.log" 2>&1 || rc=$?
date -Is > "$D/end"
printf '%d\n' "$rc" > "$D/rc"
if test "$1" = PLAN && test "$rc" = 0; then
  grep -E '^(PLANNED |SITE |CMD )' "$D/private.log"
fi
exit "$rc"
