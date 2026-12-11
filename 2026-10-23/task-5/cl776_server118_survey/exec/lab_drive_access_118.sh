#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
mount=/home/aeon/nas
printf 'OBSERVED_AT=%s\n' "$(date -Is)"
row=$(awk -v mount="$mount" '$2 == mount && $1 == "nas:/" && $3 == "fuse.sshfs" { print }' /proc/mounts)
printf 'OWNER_CONFIRMED_MOUNT expected=nas:/,%s,fuse.sshfs observed=%s\n' "$mount" "$row"
[[ -n "$row" ]] || exit 1
for mode in r w x; do
    if test "-$mode" "$mount"; then
        printf 'MOUNT_PERMISSION path=%s mode=%s result=yes\n' "$mount" "$mode"
    else
        printf 'MOUNT_PERMISSION path=%s mode=%s result=no\n' "$mount" "$mode"
    fi
done
if [[ -x "$mount" ]]; then
    df -B1 -T -- "$mount"
else
    printf 'CAPACITY unavailable: mount is not traversable by this account\n'
fi
if [[ -r "$mount" && -x "$mount" ]]; then
    printf 'FIRST_LEVEL_DIRECTORIES\n'
    find "$mount" -mindepth 1 -maxdepth 1 -type d -printf '%f\n' | sort
else
    printf 'FIRST_LEVEL_DIRECTORIES unavailable: this account lacks read or search access\n'
fi
if timeout 4 getent ahostsv4 nas; then
    printf 'NAS_NAME_SERVICE name=nas exit=0\n'
else
    printf 'NAS_NAME_SERVICE name=nas exit=%s\n' "$?"
fi
