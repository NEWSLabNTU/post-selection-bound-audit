# 118, own folder, read-only on my own run logs: wait until the queued 107-group run of the
# revised tree E has ended (runs/e2_all.done), then compare it with the continuous runs of
# tree A and of the first tree E and print the diagnosis lines and the closing terminal line.
set +e
cd /home/thsxw/k11_k6sim
while test ! -e runs/e2_all.done && tmux has-session -t k11_e2 2>/dev/null; do sleep 30; done
sleep 3
date +%Y-%m-%dT%H:%M:%S%z
cat runs/e2_all.done 2>&1
PY=/home/thsxw/cl820/venv/bin/python
echo "#### revised tree E against tree A, one continuous run of the plan each"
$PY -I -B eqcmp_01.py runs/eq4_A_01.jsonl runs/eq4_E2_01.jsonl
echo "#### revised tree E against the first tree E, one continuous run of the plan each"
$PY -I -B eqcmp_01.py runs/eq4_E_01.jsonl runs/eq4_E2_01.jsonl | sed -n '2,3p;6,9p'
echo "-- eq4_E2_01 groups $(grep -c '"event": "group"' runs/eq4_E2_01.jsonl)"
grep '"event": "start"' runs/eq4_E2_01.jsonl | cut -c1-600
grep -o '"coverage": {[^}]*}' runs/eq4_E2_01.jsonl | head -n 1
grep -E '"event": "(groups_done|diagnosis|diagnosis_error|end)"' runs/eq4_E2_01.jsonl | cut -c1-900
echo "term: $(tail -c 700 runs/eq4_E2_01.term | tr '\n' ' ')"
sha256sum probeE2/k6r3/refit19.py probeA/k6r3/refit19.py 2>&1 | cut -c1-120
pgrep -u "$(id -u)" -af 'k6groups_0|k6synth_01|k6fault_01' | cut -c1-130
tmux ls 2>&1 | cut -c1-120
cat /proc/loadavg
exit 0
