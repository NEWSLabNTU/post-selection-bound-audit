# 118, own folder, synthetic only: full-size timing of tree E, alone. Then wait for it (read-only)
# and print the compact end of its log.
cd /home/thsxw/k11_k6sim
test ! -e runs/E_full_01.jsonl
pgrep -u "$(id -u)" -af 'k6synth_01.py' && { echo "a timing process of mine is still running"; exit 3; }
grep -E 'MemAvailable' /proc/meminfo
cat /proc/loadavg
tmux new-session -d -s k11_k6E_01 -c /home/thsxw/k11_k6sim "bash /home/thsxw/k11_k6sim/runE01.sh"
sleep 12
P=$(pgrep -u "$(id -u)" -f 'k6synth_01.py treeE' | head -n 1)
echo "pid $P"
head -c 300 runs/E_full_01.term
echo
date +%Y-%m-%dT%H:%M:%S%z
set +e
tail --pid=$P -f /dev/null
date +%Y-%m-%dT%H:%M:%S%z
grep '"event": "cache"' runs/E_full_01.jsonl | sed -E 's/, "status": \{[^}]*\}//' | cut -c1-500
grep '"event": "stage"' runs/E_full_01.jsonl | sed -E 's/, "status": \{[^}]*\}//' | grep -vE '"inside": \{\}' | cut -c1-1200
grep -E '"event": "(group|memory|end)"' runs/E_full_01.jsonl | cut -c1-3500
for f in C_full_01 D_full_01 E_full_01; do echo "$f cells $(grep -c '"cells"' runs/$f.jsonl) $(grep '"cells"' runs/$f.jsonl | sha256sum)"; done
tail -n 1 runs/E_full_01.term | cut -c1-200
cat /proc/loadavg
exit 0
