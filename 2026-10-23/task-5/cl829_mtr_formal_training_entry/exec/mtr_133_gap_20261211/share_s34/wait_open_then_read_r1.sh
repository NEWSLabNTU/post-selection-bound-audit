# On the PC. The VPN to the lab network is up but 10.4.42.x does not answer (18:40); the one WiFi and VPN reconnect of this drop is used. From now on only one test of
# port 22 on 133 every 15 min, no reconnect, until 20:25 (the fixed reading of 20:30 then takes over). When it is open: one reading of 133 and the watch starts by hand.
cd "D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_133_gap_20261211"; nap() { read -t "$1" < <(sleep "$1") || true; }
end=$(date -d "2026-12-13 20:25:00" +%s); out=records/ssh133_91_turn_3.txt; [ -e "$out" ] && { echo "EXISTS $out"; exit 1; }
while :; do nap 900; [ "$(date +%s)" -ge "$end" ] && { echo "GAVE_UP $(date -Iseconds)"; exit; }
  if timeout 8 bash -c "exec 3<>/dev/tcp/10.4.42.133/22" 2>/dev/null; then echo "OPEN $(date -Iseconds)"; timeout 90 ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.133 'bash -s' < share_s34/read_turn_133_r1.sh > "$out" 2>&1; echo "SSH_RC $?" >> "$out"; tail -n 2 "$out"; exit
  else echo "closed $(date -Iseconds)"; fi; done
