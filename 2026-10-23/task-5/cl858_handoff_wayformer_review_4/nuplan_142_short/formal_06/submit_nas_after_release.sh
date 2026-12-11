set -eu
cd /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006
mount=/home/thsxw/labdrive_home
test "$(findmnt -rn --mountpoint "$mount" -o SOURCE,FSTYPE)" = 'thsxw@140.112.28.100:/home fuse.sshfs'
test -w "$mount/mtr_formal/nuplan/20261006"
printf '%s  %s\n' da1896d5a25e03aceb12f22c2c9e476ac560d8512f7e2aa6541409e4c149ac4d launch_06_nas.py | sha256sum -c -
exec /usr/bin/python3 -I -S -B /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/launch_06_nas.py submit
