export LC_ALL=C
date -Is
p=/var/tmp/thsxw_mtr_womd07_139_20261210/production
if test -d "$p"; then
 find "$p" -maxdepth 3 \( -iname '*truth*' -o -iname '*sealed*' -o -name '*真值*' -o -name '*封存*' -o -iname '*confirmation*' -o -iname '*judgement*' \) -prune -o \( -type d -o -name LEDGER_DONE -o -name 'exit.txt' \) -print | head -30
 for f in "$p"/certificate/logs/*.log "$p"/certificate/run.log "$p"/certificate/progress.jsonl "$p"/certificate/exit.txt; do
  test -r "$f" || continue; case "$f" in *truth*|*sealed*|*封存*|*真值*|*confirmation*|*judgement*) continue ;; esac
  echo "$f"; tail -3 "$f" | cut -c1-300
 done
fi
date -Is
