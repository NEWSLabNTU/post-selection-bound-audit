set -eu
# Read-only. Digests and sizes of the five small administrative records HP07-a04 left (no restricted content is printed).
date -Is
cd /home/thsxw/cl131/cl1005_multiobj/heldout/pair1303_a04
for f in HP07-a04.exit HP07-a04.bound HP07-a04/stop HP07-a04/cpu.closed HP07-a04.lease20261006; do
  printf '%s %s %s\n' "$(sha256sum "$f" | cut -d' ' -f1)" "$(stat -c '%s %a %h' "$f")" "$f"
done
cat /proc/sys/kernel/pid_max
date -Is
