nvidia-smi
set -eu
date -Ins
hostname
id -un
df -B1 -PT /mnt/evo /home/thsxw /tmp
for p in /mnt/evo /home/thsxw /tmp; do
    if test -w "$p"; then printf 'writable %s\n' "$p"; fi
done
