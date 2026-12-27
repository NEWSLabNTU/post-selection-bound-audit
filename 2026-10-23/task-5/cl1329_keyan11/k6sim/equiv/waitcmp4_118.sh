# 118, own folder, read-only on my own run logs: wait until part 2 of runEQ03.sh (all 107 groups
# with the diagnosis, tree E and then tree A) has ended, then compare tree E against tree A,
# each against its first sweep, and print the diagnosis lines and the closing terminal lines.
set +e
cd /home/thsxw/k11_k6sim
while test ! -e runs/eq4_part2.done && pgrep -u "$(id -u)" -f 'k6groups_03.py' >/dev/null; do sleep 30; done
sleep 3
date +%Y-%m-%dT%H:%M:%S%z
cat runs/eq4_part2.done 2>&1
PY=/home/thsxw/cl820/venv/bin/python
echo "#### tree E against tree A, one continuous run of the plan each (corrected driver)"
$PY -I -B eqcmp_01.py runs/eq4_A_01.jsonl runs/eq4_E_01.jsonl
for t in A E; do
  echo "#### tree $t: first sweep (reference) against the continuous run, shared indices"
  $PY -I -B eqcmp_01.py runs/eq_${t}_01.jsonl runs/eq4_${t}_01.jsonl | sed -n '2,3p;6p'
  echo "-- eq4_${t}_01 groups $(grep -c '"event": "group"' runs/eq4_${t}_01.jsonl)"
  grep -o '"coverage": {[^}]*}' runs/eq4_${t}_01.jsonl | head -n 1
  grep -E '"event": "(groups_done|diagnosis|diagnosis_error|end)"' runs/eq4_${t}_01.jsonl | cut -c1-900
  echo "term: $(tail -c 700 runs/eq4_${t}_01.term | tr '\n' ' ')"
done
pgrep -u "$(id -u)" -af 'k6groups_0' | cut -c1-130
cat /proc/loadavg
exit 0
