# 118, own folder, synthetic only. Completes the 107-group equivalence sweep: the first driver
# stopped every tree at plan index 103 (it gave the comparator no Coverage object). One tmux
# session k11_eq3 runs one CPU process at a time (runEQ03.sh). Starts nothing else, touches no
# other user's work, no GPU.
set +e
cd /home/thsxw/k11_k6sim
date +%Y-%m-%dT%H:%M:%S%z
test -e runs/eq3_E_01.jsonl && { echo "eq3_E_01 exists already"; exit 3; }
pgrep -u "$(id -u)" -af 'k6groups_0|k6synth_01' && { echo "an own run is still active"; exit 5; }
for t in A B E; do test -d probe$t || { echo "probe$t missing"; exit 4; }; done
sha256sum k6groups_03.py runEQ03.sh k6synth_01.py
grep -E 'MemAvailable' /proc/meminfo
cat /proc/loadavg
tmux new-session -d -s k11_eq3 -c /home/thsxw/k11_k6sim "bash /home/thsxw/k11_k6sim/runEQ03.sh"
sleep 100
pgrep -u "$(id -u)" -af 'k6groups_03.py' | cut -c1-140
echo "== eq3_E_01.jsonl"; cut -c1-360 runs/eq3_E_01.jsonl | head -n 4
echo "== eq3_E_01.term"; cut -c1-600 runs/eq3_E_01.term | tail -n 12
date +%Y-%m-%dT%H:%M:%S%z
exit 0
