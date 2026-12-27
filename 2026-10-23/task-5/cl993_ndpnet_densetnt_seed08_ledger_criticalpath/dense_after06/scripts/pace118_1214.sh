date -Is
M=/home/thsxw/dense_main118_20261214
C=/home/thsxw/dense_checks118_20261214/round03
N=/home/thsxw/dense_n2zero118_20261214
ps -u "$(id -u)" -o pid,ni,pcpu,stat,comm,args | awk '/[p]ython.*(compare_main_133.py|n0_ledger_r4.py|run_checks_02.py|n0_checks|landed_check|marker_readback)/ && $5 ~ /python/ {print $1,$2,$3,$4,$6,$7,$8}' | cut -c1-140
for J in "$M" "$C" "$N"; do tail -2 "$J/job.log" | cut -c1-150; done
for f in "$M"/runs/20261008_s*/timing.jsonl "$N"/runs/20261006_s*/timing.jsonl; do
  if test -f "$f"; then stat -c '%n %s %y' "$f"; fi
done
grep ' RATE ' "$C/job.log" | tail -2
tail -1 "$M/compare133_202610$1/run.log" | cut -c1-120
