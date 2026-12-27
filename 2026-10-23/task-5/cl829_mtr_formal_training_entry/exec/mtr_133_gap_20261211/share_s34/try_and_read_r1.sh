# On the PC: up to N tests of port 22 on 133, W s apart; when open, one read-only reading of 133 and, 8 s later, of 139; also the port of 241. No reconnect.
# usage: try_and_read_r1.sh N W OUT133 OUT139
cd "D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_133_gap_20261211"; nap() { read -t "$1" < <(sleep "$1") || true; }
open() { timeout 8 bash -c "exec 3<>/dev/tcp/10.4.42.$1/22" 2>/dev/null; }
rd() { [ -e "$3" ] && { echo "EXISTS $3"; return; }; timeout 90 ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.$1 'bash -s' < "$2" > "$3" 2>&1; echo "SSH_RC $?" >> "$3"; echo "READ $1 $(tail -n 1 "$3") $(sha256sum "$3")"; }
for k in $(seq 1 "$1"); do if open 133; then echo "133 open $(date -Iseconds)"; rd 133 share_s34/read_turn_133_r1.sh "$3"; nap 8; open 139 && { echo "139 open"; rd 139 share_s34/read_short_r1.sh "$4"; } || echo "139 closed"; nap 8; open 241 && echo "241 open" || echo "241 closed"; echo "TRY_END read"; exit; fi
  echo "133 closed $(date -Iseconds)"; [ "$k" -lt "$1" ] && nap "$2"; done; echo "TRY_END not open"
