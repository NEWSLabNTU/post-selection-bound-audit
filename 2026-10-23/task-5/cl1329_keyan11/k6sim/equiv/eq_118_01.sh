# 118, own folder, synthetic only. Equivalence sweep of all 107 groups on the 300-window probe world:
# session k11_eq_EB runs tree E and then tree B; session k11_eq_A runs tree A (the slim tree before
# any distance vectorisation). Each is one CPU process. Starts nothing else, touches no other user's work.
set +e
cd /home/thsxw/k11_k6sim
date +%Y-%m-%dT%H:%M:%S%z
ls -d probe* tree? 2>/dev/null | tr '\n' ' '; echo
test -e runs/eq_E_01.jsonl && { echo "eq_E_01 exists already"; exit 3; }
PY=/home/thsxw/cl820/venv/bin/python
if test ! -e probeA; then $PY -I -B mkprobe.py treeA probeA 300 54100 160; fi
for t in A B E; do test -d probe$t || { echo "probe$t missing"; exit 4; }; done
sha256sum k6groups_01.py runEQ01.sh
grep -E 'MemAvailable' /proc/meminfo
cat /proc/loadavg
tmux new-session -d -s k11_eq_EB -c /home/thsxw/k11_k6sim "bash /home/thsxw/k11_k6sim/runEQ01.sh E B"
tmux new-session -d -s k11_eq_A -c /home/thsxw/k11_k6sim "bash /home/thsxw/k11_k6sim/runEQ01.sh A"
sleep 75
pgrep -u "$(id -u)" -af 'k6groups_01.py' | cut -c1-140
for t in E A; do echo "== $t"; cut -c1-330 runs/eq_${t}_01.jsonl | head -n 4; cat runs/eq_${t}_01.term | cut -c1-600; done
date +%Y-%m-%dT%H:%M:%S%z
exit 0
