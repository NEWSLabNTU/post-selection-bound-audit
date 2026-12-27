set -u
# Read-only on 139 (owner's question 2026-12-12 13:0x: why is the card empty). Trigger 3 r2 log, noise driver r5 log,
# segment folders, hold/stop files, space, trigger 4 log, the epoch receipts 139 sees on the NAS, card users.
# No writes, no signals, no labels.
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
R8=/var/tmp/thsxw_mtr_womd08_139_20261212
NAS8=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261008
echo "NOW $(date -Iseconds) $(hostname)"
echo "== TMUX"; tmux ls 2>&1; for s in $(tmux ls -F '#S' 2>/dev/null); do tmux list-windows -t "$s" -F "#S #W pane_dead=#{pane_dead} cmd=#{pane_current_command}" 2>&1; done
echo "== TRIG3"; tail -n 12 "$N/trig/noise_r2.log" | cut -c1-400
echo "== DRIVER"; ls -l --time-style=full-iso "$N/noise/driver.log"
grep -vE 'UserWarning|IntTensor|warnings.warn|^NOISE_PROGRESS' "$N/noise/driver.log" | cut -c1-900 | tail -n 40
echo "== DRIVER_PROGRESS_LAST"; grep '^NOISE_PROGRESS' "$N/noise/driver.log" | tail -n 3 | cut -c1-400
echo "== NOISE_DIR"; ls -la --time-style=full-iso "$N/noise" | cut -c1-200
for d in "$N"/noise/seg_*; do [ -d "$d" ] || continue; echo "-- $d"; ls -la --time-style=full-iso "$d" | grep -v '\.npz' | tail -n 14 | cut -c1-200; echo "files $(find "$d" -type f | wc -l) bytes $(du -sb "$d" | cut -f1)"; done
echo "== VERIFY_LOGS"; for f in "$N"/noise/*.verify.log; do [ -e "$f" ] && { echo "-- $f"; tail -n 5 "$f" | cut -c1-600; }; done
echo "== HOLD_STOP"; ls -l --time-style=full-iso "$N/noise/HOLD_NEW_SEGMENTS" "$N/noise/STOP_NOW" 2>&1
echo "== RESERVE_ALLOT"; cat "$N/noise/RESERVE.json" 2>&1; echo; cat "$N/tools/ALLOT_139_r1.txt" 2>&1; cat "$N/tools/PLAN_S07_0P1M.txt" 2>&1
echo "== SPACE"; df -B1 --output=target,size,used,avail /var/tmp | tail -n 1; du -sb "$N" "$R8" /var/tmp/thsxw_mtr_womd07_139_20261210 2>/dev/null
echo "== TRIG4"; tail -n 20 "$R8/trig/s08.log" | cut -c1-400; ls -la --time-style=full-iso "$R8" "$R8/locks" 2>&1 | cut -c1-200
echo "== NAS8"; timeout 60 ls -l --time-style=full-iso "$NAS8"/ | grep -E 'epoch=0(2[89]|3[0-9]|4[0-9])' | cut -c1-260
echo "== OWN_PROCS"; pgrep -u thsxw -af 'noise|zero_n2|womd08|production_s0|trig' | cut -c1-240
echo "== GPU"; nvidia-smi --query-gpu=index,name,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "APP $p,$m,$o started $(ps -o lstart= -p "${p// /}" 2>/dev/null)"; done
echo READ139_IDLE_END
