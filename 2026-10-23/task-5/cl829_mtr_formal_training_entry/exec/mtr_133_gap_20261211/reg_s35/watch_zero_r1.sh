# On the PC: from 07:00 on 12-13 reads both hosts once every two hours, at most five times, until the new queue has run seed 06's
# zero check on both hosts or a queue reports a stop. Read-only.
cd "D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_133_gap_20261211"; t=$(date -d '2026-12-13 07:00:00' +%s)
for k in 1 2 3 4 5; do
  while [ "$(date +%s)" -lt "$t" ]; do read -t 60 < <(sleep 60) || true; done; ok=0
  for h in 139 133; do f=records/ssh${h}_56_regq_$k.txt; timeout 60 ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.$h 'bash -s' < reg_s35/read_regq_r1.sh > $f 2>&1; echo "SSH_RC $?" >> $f; cat $f
    grep -qE 'RQ_ZERO_EXIT seed 06|RQ_STOP|RQ_REPORT|RQ_GAVE_UP' $f && ok=$((ok+1)); read -t 7 < <(sleep 7) || true; done
  [ $ok = 2 ] && break; t=$((t+7200)); done; echo "WATCH_END reads $k $(date -Iseconds)"
