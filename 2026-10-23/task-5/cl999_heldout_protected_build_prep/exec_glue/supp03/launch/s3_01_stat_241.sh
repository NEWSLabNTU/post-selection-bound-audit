set -eu
# CL999A supplement 03, read-only: mode and owner of the per-system sealed directory entry (stat of the entry itself,
# no listing of any directory), and the stat error on HANDOFF.bin. Writes nothing.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
whoami
B=/home/thsxw/cl131/cl449_blindfit/real_fit
for s in 20261006 20261007 20261008; do
  d="$B/s$s/sealed/s$s"
  printf "s%s dir entry: " "$s"; stat -c '%F mode %a owner %U' "$d" 2>&1 || true
  printf "s%s HANDOFF.bin: " "$s"; stat -c '%s' "$d/HANDOFF.bin" 2>&1 | sed "s#$B#<RF>#g" || true
done
