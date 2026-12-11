#!/usr/bin/env bash
set -eu
test "$$" = 1
exec 9<"$1"
cd /
mount --make-rprivate /
mount -t tmpfs tmpfs /home
mount -t tmpfs tmpfs /mnt
export PATH=/usr/lib/wsl/lib:/usr/bin:/bin
set +e
output=$(bash --noprofile --norc /proc/self/fd/9 2>&1)
rc=$?
set -e
printf '%s\n' "$output"
test "$rc" = 3
grep -Fq 'STOP: card 1 is on bus' <<< "$output"
test ! -e /home/thsxw/cl417_exposure/mx_r3
echo "A_WRONG_CARD_NO_DEPLOY rc=$rc"
