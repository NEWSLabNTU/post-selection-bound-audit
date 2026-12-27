# PC side, reads only the saved records of watch_all_s07_s06_pc.sh.  Returns when a record shows a silent stop: the production chain is gone without
# CHAIN_COMPLETE, a waiting comparison is gone before its end line, or the newest record is older than 130 minutes (the reading loop itself is gone).
# Returns quietly when the comparison of seed 06 has ended.  Usage: bash watch_stale_pc.sh      (test: ... test RECORD)
look() {
  local f=$1 chain proc
  grep -q '^READ_END' "$f" || { echo NO_READING; return; }
  chain=$(sed -n '/^== chain/,/^== prod_formal/p' "$f"); proc=$(sed -n '/^== processes/,$p' "$f")
  if sed -n '/^== full comparison 06/,$p' "$f" | grep -q 'FULL_EXIT\|FULL_NOT_RUN'; then echo ENDED; return; fi
  if ! grep -q 'CHAIN_COMPLETE\|CHAIN_STOPPED' <<< "$chain" && ! grep -q 'chain_prod_s07' <<< "$proc"; then echo CHAIN_GONE; return; fi
  if ! grep -q 'prod_certificate_s07 \(READBACK_EXIT\|NOT_READ_BACK\)' "$f" && ! grep -q 'readback_s07' <<< "$proc"; then echo READBACK_GONE; return; fi
  if ! grep -q 'run_full_s06' <<< "$proc"; then echo COMPARISON_GONE; return; fi
  echo FINE
}
if [ "$1" = test ]; then look "$2"; exit 0; fi
cd 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records' || exit 2
for i in $(seq 1 160); do
  F=$(ls s07_all_watch_*.txt | tail -n 1); S=$(look "$F"); AGE=$(( ($(date +%s) - $(date -r "$F" +%s)) / 60 ))
  if [ "$S" != FINE ] && [ "$S" != NO_READING ]; then echo "$(date '+%F %T') $F $S"; exit 0; fi
  if [ $AGE -gt 130 ]; then echo "$(date '+%F %T') $F age $AGE min LOOP_GONE"; exit 0; fi
  sleep 600
done
echo LIMIT
