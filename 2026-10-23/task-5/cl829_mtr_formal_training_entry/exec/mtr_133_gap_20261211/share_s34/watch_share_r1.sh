# On the PC: from 08:10 on 12-13 reads the new queue of both hosts once every two hours, at most six times, until the zero checks of
# all three seeds have run on both hosts or a queue reports a stop. Read-only. Replaces reg_s35/watch_zero_r1.sh (old queue's log).
cd "D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_133_gap_20261211"; t=$(date -d '2026-12-13 08:10:00' +%s); stopped=0
for k in 1 2 3 4 5 6; do
  while [ "$(date +%s)" -lt "$t" ]; do read -t 60 < <(sleep 60) || true; done; ok=0
  for h in 139 133; do f=records/ssh${h}_70_shareq_$k.txt; { echo "LINES_Q=60"; cat share_s34/read_shareq_r1.sh; } | timeout 60 ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.$h 'bash -s' > $f 2>&1; echo "SSH_RC $?" >> $f; cat $f
    [ "$(grep -c '^0[678] zero_reg_01 ZERO_N2_COMPLETE' $f)" = 3 ] && ok=$((ok+1)); grep -qE ' SQ_(STOP|REPORT|GAVE_UP|NAS_SLOW)' $f && stopped=1; read -t 7 < <(sleep 7) || true; done
  [ $ok = 2 ] || [ $stopped = 1 ] && break; t=$((t+7200)); done; echo "WATCH_END reads $k both_done $ok stopped $stopped $(date -Iseconds)"
