date -Is
N=/home/thsxw/labdrive_home
test -d "$N" && stat -c '%n %U %a' "$N"
findmnt -M "$N" -o TARGET,FSTYPE
mountpoint "$N"
command -v sshfs
test -d "$N/mtr_formal/womd_241_20261205/20261006" && echo NAS06_VISIBLE || echo NAS06_UNAVAILABLE
cd /home/thsxw/cl1286_mtr06_gpu0
sha256sum EXIT.txt run.log verified_inputs.log
tail -9 run.log
date -Is
