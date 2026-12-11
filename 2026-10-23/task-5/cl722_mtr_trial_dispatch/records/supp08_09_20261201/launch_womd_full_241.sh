nvidia-smi -L
set -euo pipefail
date -Ins
umask 077
cd /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
set -C
test ! -e full_run01.log
test ! -e full_run01.pid
test ! -e full_run01.exit
test -s trial_run01.exit
test "$(cat trial_run01.exit)" = 0
printf '%s  %s\n' e37132da305ebf93c53896e1fe4e6688e8bf258b1c0d2d42b81b4d546da364de womd_owner_mount_241.py da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1 source_manifest.json | sha256sum -c -
export CUDA_VISIBLE_DEVICES=''
nohup bash -c 'set -o noclobber
timeout 36h nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B womd_owner_mount_241.py full da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1
rc=$?
printf "%s\n" "$rc" > full_run01.exit
exit "$rc"' > full_run01.log 2>&1 < /dev/null &
p=$!
printf '%s\n' "$p" > full_run01.pid
printf 'SUPP09_WOMD_LAUNCHED %s %s\n' full "$p"
date -Ins
