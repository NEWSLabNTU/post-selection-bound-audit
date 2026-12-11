nvidia-smi
set -euo pipefail
date -Ins
hostname
id -u
MOUNT=/home/thsxw/labdrive_home
SOURCE=/home/thsxw/cl722_supp06_20261129
printf '%s\n' 'SUPP09_MOUNT_EXPECTED thsxw@140.112.28.100:/home fuse.sshfs /home/thsxw/labdrive_home'
findmnt -rn -M "$MOUNT" -o SOURCE,FSTYPE,TARGET,MAJ:MIN || true
if findmnt -rn -M "$MOUNT" -o SOURCE,FSTYPE,TARGET | awk '$1 == "thsxw@140.112.28.100:/home" && $2 == "fuse.sshfs" && $3 == "/home/thsxw/labdrive_home" {ok=1} END {exit !ok}'; then
    timeout 12s stat -c 'SUPP09_MOUNT_ENTRY %d %i %F %n' "$MOUNT" "$MOUNT/cl820_sample1024" "$MOUNT/Drive"
    timeout 12s df -B1 --output=source,avail,target "$MOUNT"
    if timeout 12s test -e "$MOUNT/mtr_womd_lzf_v1"; then
        timeout 12s stat -c 'SUPP09_DEST_EXISTS %d %i %F %n' "$MOUNT/mtr_womd_lzf_v1"
    else
        printf '%s\n' SUPP09_DEST_ABSENT
    fi
else
    printf '%s\n' SUPP09_OWNER_MOUNT_ABSENT_OR_DIFFERENT
fi
test -d "$SOURCE"
sha256sum "$SOURCE/build_bindings.json"
tail -n 1 "$SOURCE/build.log"
ps -u "$UID" -o pid=,ppid=,stat=,etime=,args= | awk 'tolower($0) ~ /train_entry|wayformer|womd|autobot|motiontransformer|mtr|cl722/ && tolower($0) !~ /awk|cl807|cl788/'
date -Ins
