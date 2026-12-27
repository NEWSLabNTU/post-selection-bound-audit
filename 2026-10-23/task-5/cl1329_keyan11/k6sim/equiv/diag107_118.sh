# 118, own folder, read-only on my own run logs: why the three group sweeps (trees A, E, B)
# ended after 103 groups. Prints the closing traceback of each terminal log, the keys of the
# last groups written, and the planned keys from index 100 on. Starts no computation on data.
set +e
cd /home/thsxw/k11_k6sim
date +%Y-%m-%dT%H:%M:%S%z
for t in eq_A_01 eq_E_01 eq_B_01; do
  echo "== $t term, last 28 lines"
  tail -n 28 runs/$t.term | cut -c1-220
  echo "== $t last group lines (index, key, seconds, digest)"
  grep '"event": "group"' runs/$t.jsonl | tail -n 4 | cut -c1-40
  grep '"event": "group"' runs/$t.jsonl | tail -n 4 | grep -o '"index": [0-9]*, "key": \[[^]]*\]'
done
echo "== own processes"
pgrep -u "$(id -u)" -af 'k6groups_0|k6synth_01' | cut -c1-130
echo "== tmux"
tmux ls 2>&1 | cut -c1-120
cat /proc/loadavg
exit 0
