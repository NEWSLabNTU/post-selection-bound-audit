# 118, own folder, read-only on my own run logs: wait until the tree A sweep has written all
# 107 groups or has ended, then compare the group digests of trees E and B against tree A and
# print the closing lines of each run. Same comparison tool as waitcmp_118.sh.
set +e
cd /home/thsxw/k11_k6sim
while test "$(grep -c '"event": "group"' runs/eq_A_01.jsonl)" -lt 107 && pgrep -u "$(id -u)" -f 'k6groups_01.py probeA' >/dev/null; do sleep 30; done
sleep 5
date +%Y-%m-%dT%H:%M:%S%z
pgrep -u "$(id -u)" -af 'k6groups_0|k6synth_01' | cut -c1-130
F=""
for f in runs/eq_E_01.jsonl runs/eq2_E_01.jsonl runs/eq_B_01.jsonl; do test -e $f && F="$F $f"; done
/home/thsxw/cl820/venv/bin/python -I -B eqcmp_01.py runs/eq_A_01.jsonl $F
for t in eq_A_01 eq_E_01 eq_B_01; do
  echo "-- $t groups $(grep -c '"event": "group"' runs/$t.jsonl)"
  grep -E '"event": "(groups_done|diagnosis|diagnosis_error)"' runs/$t.jsonl | cut -c1-400
  test -e runs/$t.term && echo "term: $(tail -c 160 runs/$t.term | tr '\n' ' ')"
done
echo "-- B_full_02 stages $(grep -c '"event": "stage"' runs/B_full_02.jsonl)"
grep -E '"event": "(result|done|end)"' runs/B_full_02.jsonl | cut -c1-300
tail -c 200 runs/B_full_02.term | tr '\n' ' '; echo
cat /proc/loadavg
exit 0
