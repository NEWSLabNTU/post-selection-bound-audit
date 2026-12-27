date -Is
M=/home/thsxw/dense_main118_20261214
C=/home/thsxw/dense_checks118_20261214/round03
N=/home/thsxw/dense_n2zero118_20261214
tmux list-sessions -F '#S' | grep -E '^(dense_main118|cl1187_checks03|dense_n2zero118|after0[78]_cmp)$'
for J in "$M" "$C" "$N"; do
  echo "$J"
  ls "$J/done" | cut -d_ -f1 | sort | uniq -c | head
  if test -e "$J/MISMATCH"; then echo MISMATCH; fi
  grep -E 'JOB_END|STOPPED|BROKEN|GATE_V_HIT|MISMATCH|rc=[1-9]|FAIL|Traceback|Error|LOW_SPACE|WAIT_CARD' "$J/job.log" | tail -12 | cut -c1-250
  tail -3 "$J/job.log" | cut -c1-240
done
echo "checks done $(ls "$C/done" | wc -l)"
for s in 07 08; do
  W=$M/compare133_202610$s
  if test -d "$W"; then echo "$W"; tail -2 "$W/run.log" | cut -c1-200; else echo "no comparison $s"; fi
done
