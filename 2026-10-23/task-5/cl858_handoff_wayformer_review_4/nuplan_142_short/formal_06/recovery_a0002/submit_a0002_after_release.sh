set -eu
cd /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006
mount=/home/thsxw/labdrive_home
test "$(findmnt -rn --mountpoint "$mount" -o SOURCE,FSTYPE)" = 'thsxw@140.112.28.100:/home fuse.sshfs'
test -w "$mount/mtr_formal/nuplan/20261006"
printf '%s  %s\n' 0d10b05b48a03886ceac2c76661a27e646ecabd63d4773a62bf7a8166bc5d636 launch_06_nas_a0002.py | sha256sum -c -
exec /usr/bin/python3 -I -S -B /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/launch_06_nas_a0002.py submit
