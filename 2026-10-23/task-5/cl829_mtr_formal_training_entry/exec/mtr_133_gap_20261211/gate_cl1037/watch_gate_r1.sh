# On the PC: three reads of both hosts on 12-13 (08:10, 10:00, 11:30) for the report due at 12:00; ends at once when a queue reports a stop.
# Read-only. Replaces share_s34/watch_share_r1.sh (its third read would have come at 12:10, after the report is due).
cd "D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_133_gap_20261211"; k=0; stopped=0
for at in "2026-12-13 08:10:00" "2026-12-13 10:00:00" "2026-12-13 11:30:00"; do k=$((k+1)); t=$(date -d "$at" +%s)
  while [ "$(date +%s)" -lt "$t" ]; do read -t 60 < <(sleep 60) || true; done
  for h in 139 133; do f=records/ssh${h}_72_gate_$k.txt; { echo "LINES_Q=60"; cat share_s34/read_shareq_r1.sh share_s34/read_cert_r1.sh gate_cl1037/read_run_r1.sh; } | timeout 150 ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.$h 'bash -s' > $f 2>&1
    echo "SSH_RC $?" >> $f; cat $f; grep -qE ' SQ_(STOP|REPORT|GAVE_UP|NAS_SLOW)' $f && stopped=1; read -t 7 < <(sleep 7) || true; done
  [ $stopped = 1 ] && break; done; echo "WATCH_END reads $k stopped $stopped $(date -Iseconds)"
