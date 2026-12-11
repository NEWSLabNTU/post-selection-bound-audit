nvidia-smi
set -eu
date -Ins
for tool in timeout nice ionice rsync scp ssh; do
    if command -v "$tool"; then :; else printf 'UNAVAILABLE %s\n' "$tool"; fi
done
if ip route get 10.2.15.142; then :; else printf 'NO_ROUTE_TO_142\n'; fi
src=/mnt/disk1/thsxw/cl680_mtr_pilot/a/out
stat -c '%n %s %y' "$src/0.h5" "$src/file_list.pkl"
timeout 1200s nice -n 19 ionice -c 2 -n 7 sha256sum "$src/0.h5" "$src/file_list.pkl"
date -Ins
