nvidia-smi -L
set -euo pipefail
date -Ins
umask 077
cd /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
set -C
test -s trial_run01.exit
test ! -e trial_run02.log
test ! -e trial_run02.exit
test ! -e trial_run02.pid
printf '%s  %s\n' 419957098e3328e5ad57a9a123845b8b2611b659733a7b27d389540bcbe73fb5 womd_owner_mount_241_r2.py da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1 source_manifest.json | sha256sum -c -
export CUDA_VISIBLE_DEVICES=''
nohup bash -c 'set -o noclobber
timeout 36h nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B womd_owner_mount_241_r2.py trial da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1
rc=$?
printf "%s\n" "$rc" > trial_run02.exit
exit "$rc"' > trial_run02.log 2>&1 < /dev/null &
p=$!
printf '%s\n' "$p" > trial_run02.pid
printf 'SUPP10_WOMD_LAUNCHED %s %s\n' trial "$p"
date -Ins
