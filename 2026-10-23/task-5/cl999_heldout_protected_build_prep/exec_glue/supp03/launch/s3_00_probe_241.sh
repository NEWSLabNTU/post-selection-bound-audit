set -eu
# CL999A supplement 03, read-only probe: names and sizes in W and W/inputs; the three handoff files by exact path
# (size and mode only, no directory listing above them). Writes nothing.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
W=/home/thsxw/cl999_ho7b_decision
echo "== W"; ls -la "$W" | awk 'NR>1{print $1, $5, $9}'
echo "== W/inputs"; ls -la "$W/inputs" | awk 'NR>1{print $1, $5, $9}'
B=/home/thsxw/cl131/cl449_blindfit/real_fit
for s in 20261006 20261007 20261008; do
  f="$B/s$s/sealed/s$s/HANDOFF.bin"
  if test -f "$f"; then echo "handoff s$s: bytes $(stat -c %s "$f") mode $(stat -c %a "$f") readable $(test -r "$f" && echo yes || echo no)"; else echo "handoff s$s: not a regular file"; fi
done
