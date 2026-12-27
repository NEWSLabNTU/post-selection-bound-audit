# On the PC: reads 133 (read_reserve_r1.sh, read-only) at 15:25 and, until a driver log of the queue shows a space gate with reserve 0, at
# most 3 times more, 8 min apart. Read-only.
cd "D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_133_gap_20261211"; nap() { read -t "$1" < <(sleep "$1") || true; }
t=$(date -d "2026-12-13 15:25:00" +%s); while [ "$(date +%s)" -lt "$t" ]; do nap 30; done
for k in 1 2 3 4; do f=records/ssh133_88_reserve_after_$k.txt; timeout 90 ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.133 'bash -s' < reserve_cl1067/read_reserve_r1.sh > $f 2>&1; echo "SSH_RC $?" >> $f
  echo "#### read $k $(date -Iseconds) $(tail -n 1 $f)"; n=$(grep -c '^SPACE_GATE .*"reserve": 0, ' $f); grep -E '^(SPACE_LOW_LINES|DENSE_OWN|[0-9]+ /$)' $f; grep -E 'SQ_(STOP|REPORT|SPACE_LOW|GAVE_UP)' $f | cut -c1-300
  [ "$n" -gt 0 ] && { grep -B1 -A2 '^SPACE_GATE .*"reserve": 0, ' $f | cut -c1-700; echo "GATE_LINE_SEEN $n"; break; }; [ $k -lt 4 ] && nap 480; done; echo "WATCH_LINE_END $(date -Iseconds)"
