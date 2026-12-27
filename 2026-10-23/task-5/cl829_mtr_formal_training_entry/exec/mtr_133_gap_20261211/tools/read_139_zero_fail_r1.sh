set -u
# CL1017-17 read-only on 139 after the zero check refused at the anchors path: trigger-3 log, zero log head and tail,
# symlinks of the noise folder, size of the seed-07 shared folder, free space, tmux, own processes, card. No writes.
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
date -Iseconds
echo "--- trig/noise.log"; cut -c1-300 "$N/trig/noise.log" | tail -n 25
echo "--- zero_n2_01.log"; grep -vE 'UserWarning|warnings.warn' "$N/zero_n2_01.log" | cut -c1-300 | head -n 8; echo ...; grep -vE 'UserWarning|warnings.warn' "$N/zero_n2_01.log" | cut -c1-300 | tail -n 8
echo "--- N"; ls -la --time-style=+%m-%d_%H:%M "$N" | cut -c1-200
[ -e "$N/zero_n2_01" ] && { echo "--- zero_n2_01"; ls -la --time-style=+%m-%d_%H:%M "$N/zero_n2_01" | head -n 8; }
REAL=$(readlink -f "$N/shared"); echo "SHARED_REAL $REAL"
[ -L "$REAL" ] && echo "SHARED_REAL_IS_LINK"
du -sb "$REAL" | sed 's/^/SHARED_BYTES /'
find "$REAL" -type f | wc -l | sed 's/^/SHARED_FILES /'
find "$REAL" -type l | wc -l | sed 's/^/SHARED_LINKS /'
find "$REAL" -maxdepth 2 -type l -printf 'LINK %p -> %l\n' | head -n 10
ls -la "$REAL" | cut -c1-160
df -B1 --output=avail /var/tmp | tail -n 1 | sed 's/^/VARTMP_AVAIL /'
tmux ls 2>&1
pgrep -u thsxw -af 'trig139|zero_n2|noise_driver|noise_s07|production_s07|run_s07' | cut -c1-200
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "APP $p,$m,$o"; done
nvidia-smi -i 0 --query-gpu=memory.free,memory.total --format=csv,noheader
echo CL1017_17_READ139_ZERO_END
