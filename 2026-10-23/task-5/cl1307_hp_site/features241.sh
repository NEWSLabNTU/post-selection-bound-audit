set -eu
export LC_ALL=C PATH=/usr/bin:/bin
date -Is
test "$(id -un)" = thsxw && test "$(id -u)" != 0 || exit 22
/usr/bin/bwrap --help | awk '$1 ~ /^--(unshare-pid|unshare-net|unshare-ipc|new-session|cap-drop|clearenv|die-with-parent|dev-bind|tmpfs|perms|chmod|proc|ro-bind|remount-ro)$/ {print $1}'
for dir in /home /mnt/evo; do
    findmnt -n -T "$dir" -o FSTYPE,OPTIONS | awk -v d="$dir" '{printf "%s type=%s quota_option_seen=%d\n",d,$1,($2 ~ /quota|usrj|prjj/)}'
done
date -Is
