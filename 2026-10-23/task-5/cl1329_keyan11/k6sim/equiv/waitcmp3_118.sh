# 118, own folder, read-only on my own run logs: wait until part 1 of runEQ03.sh (index 100 to
# 106 for trees E, B, A) has ended, then compare the group digests between trees and against
# the earlier sweeps, and print the directed group's coverage line and the closing terminal lines.
set +e
cd /home/thsxw/k11_k6sim
while test ! -e runs/eq3_part1.done && tmux has-session -t k11_eq3 2>/dev/null; do sleep 20; done
sleep 3
date +%Y-%m-%dT%H:%M:%S%z
cat runs/eq3_part1.done 2>&1
PY=/home/thsxw/cl820/venv/bin/python
echo "#### trees E and B against tree A, index 100 to 106 (corrected driver)"
$PY -I -B eqcmp_01.py runs/eq3_A_01.jsonl runs/eq3_E_01.jsonl runs/eq3_B_01.jsonl
for t in A E B; do
  echo "#### tree $t: first sweep (reference) against the corrected driver, shared indices"
  $PY -I -B eqcmp_01.py runs/eq_${t}_01.jsonl runs/eq3_${t}_01.jsonl | sed -n '2,3p;6p'
  echo "-- eq3_${t}_01 groups $(grep -c '"event": "group"' runs/eq3_${t}_01.jsonl)"
  grep '"event": "group"' runs/eq3_${t}_01.jsonl | grep -o '"digest": "[0-9a-f]*", "event": "group", "index": [0-9]*, "key": \[[^]]*\]'
  grep -o '"coverage": {[^}]*}' runs/eq3_${t}_01.jsonl
  grep -E '"event": "(groups_done|end)"' runs/eq3_${t}_01.jsonl | cut -c1-330
  echo "term: $(tail -c 700 runs/eq3_${t}_01.term | tr '\n' ' ')"
done
pgrep -u "$(id -u)" -af 'k6groups_0' | cut -c1-130
cat /proc/loadavg
exit 0
