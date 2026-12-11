set -u
umask 077
# CL999G supplement 02, g2_05: read-only.  Digest every file under the v0L_a1 private root (including runtime/), without
# printing any content, and give the exit-file time for the run duration.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
W=/home/thsxw/cl999_ho7b_decision
P="$W/private_ho7b_v0L_a1"
echo "files under private root: $(find "$P" -type f | wc -l)"
find "$P" -type f -printf '%s %P\n' | sort -k2
(cd "$P" && find . -type f -print0 | sort -z | xargs -0 sha256sum)
echo "exit file mtime: $(stat -c %y -- "$W/run_v0L_a1.exit")"
if pgrep -f restage_v0L.py >/dev/null; then echo "restage process still present"; else echo "no restage process"; fi
echo "== end $(date '+%F %T %z')"
