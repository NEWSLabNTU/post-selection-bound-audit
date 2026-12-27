set -euCo pipefail
umask 077
s=$1
case "$s" in 07|08) ;; *) exit 64 ;; esac
cd "/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/h/MT139-CL1311-$s-a01"
exec >parent.log 2>&1
trap 'rc=$?; printf "%s\n" "$rc" > "/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/h/MT139-CL1311-$s-a01/EXIT"' EXIT
date -Is
cd code
test "$(sha256sum PACKAGE.sha256 | cut -c1-64)" = "$2"
sha256sum -c --quiet PACKAGE.sha256
cd ..
test "$(sha256sum release.json | cut -c1-64)" = "$3"
env -i HOME=/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/h PATH=/usr/bin:/bin LC_ALL=C.UTF-8 PYTHONNOUSERSITE=1 CUDA_VISIBLE_DEVICES='' /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/vt/thsxw_mtr_womd07_139_20261210/runtime/bin/python -Bsu code/caller.py "$s"
test -f CLOSED.json
test ! -e HOLD
date -Is
