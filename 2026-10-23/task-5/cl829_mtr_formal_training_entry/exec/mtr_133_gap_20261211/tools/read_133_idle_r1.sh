set -u
# Read-only on 133 (owner's question 2026-12-12 13:0x: why is the card not used by this account). Trigger 1 log, noise
# driver r5 log, trigger 2 log, hold/stop/lock files, space, card users (own or other only; no other account's name or
# path printed). Seed-06 middle: presence and file times of its markers only, no content. No writes, no signals, no labels.
D=/var/tmp/thsxw_mtr_womd07_133_20261211
R8=/var/tmp/thsxw_mtr_womd08_133_20261212
M=/mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210
Q=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_133_middle_stage_20261210/computed
NASP=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_0p1m_20261212
NAS8=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261008
echo "NOW $(date -Iseconds) $(hostname)"
echo "== TMUX"; for s in $(tmux ls -F '#S' 2>/dev/null); do tmux list-windows -t "$s" -F "#S #W pane_dead=#{pane_dead} cmd=#{pane_current_command}" 2>&1; done
echo "== TRIG1"; grep -v TRIG1_WAIT "$D/trig/noise.log" | cut -c1-500 | tail -n 30; echo "-- waits"; grep TRIG1_WAIT "$D/trig/noise.log" | tail -n 4 | cut -c1-300
echo "== DRIVER"; ls -l --time-style=full-iso "$D/noise/driver.log" 2>&1
[ -e "$D/noise/driver.log" ] && grep -vE 'UserWarning|IntTensor|warnings.warn|^NOISE_PROGRESS' "$D/noise/driver.log" | cut -c1-900 | tail -n 40
echo "== DRIVER_PROGRESS_LAST"; [ -e "$D/noise/driver.log" ] && grep '^NOISE_PROGRESS' "$D/noise/driver.log" | tail -n 3 | cut -c1-400
echo "== NOISE_DIR"; ls -la --time-style=full-iso "$D/noise" "$D/locks" 2>&1 | cut -c1-200
for d in "$D"/noise/seg_*; do [ -d "$d" ] || continue; echo "-- $d"; ls -la --time-style=full-iso "$d" | grep -v '\.npz' | tail -n 14 | cut -c1-200; echo "files $(find "$d" -type f | wc -l) bytes $(du -sb "$d" | cut -f1)"; done
for f in "$D"/noise/*.nascopy.log; do [ -e "$f" ] && { echo "-- $f"; tail -n 6 "$f" | cut -c1-400; }; done
echo "== RESERVE"; cat "$D/noise/RESERVE.json" 2>&1; echo
echo "== S06_MARKERS"; ls -l --time-style=full-iso "$M/run.log" "$Q/MIDDLE_VERIFIED.json" 2>&1 | cut -c1-250; echo "done_lines $(grep -c '^S06_MIDDLE_DONE' "$M/run.log" 2>/dev/null)"; echo "s06_pids $(pgrep -u thsxw -f 'certificate_middle_20261210/[r]un_middle.py|certificate_tail_5109_5858_20261210/[s]egment.py' | tr '\n' ' ')"
echo "== TRIG2"; tail -n 20 "$R8/trig/s08.log" | cut -c1-400; ls -la --time-style=full-iso "$R8/locks" 2>&1 | cut -c1-200
echo "== NAS"; timeout 60 ls -la --time-style=full-iso "$NASP" "$NASP/segments" 2>&1 | cut -c1-200; timeout 60 ls -l --time-style=full-iso "$NAS8"/ | grep -E 'epoch=0(2[89]|3[0-9]|4[0-9])' | cut -c1-260
echo "== SPACE"; df -B1 --output=target,size,used,avail /var/tmp /mnt/p5plus 2>&1 | tail -n 2
echo "== OWN_PROCS"; pgrep -u thsxw -af 'noise|zero_n2|womd08|[r]un_ledger_133|[p]redict_ledger_133|chain133|trig' | cut -c1-240
echo "== GPU"; nvidia-smi --query-gpu=index,name,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "APP $p,$m,$o started $(ps -o lstart= -p "${p// /}" 2>/dev/null)"; done
echo READ133_IDLE_END
