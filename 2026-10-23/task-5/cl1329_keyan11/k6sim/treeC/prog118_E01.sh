# Read-only progress of my full-size tree E timing run on 118. Waits up to 540 s for it to leave.
cd /home/thsxw/k11_k6sim
P=$(pgrep -u "$(id -u)" -f 'k6synth_01.py treeE' | head -n 1)
if test -n "$P"; then timeout 540 tail --pid=$P -f /dev/null || true; fi
date +%Y-%m-%dT%H:%M:%S%z
pgrep -u "$(id -u)" -af 'k6synth_01.py treeE' || echo "process gone"
grep '"event": "stage"' runs/E_full_01.jsonl | grep -o '"stage": "[a-z_]*"' | tr '\n' ' ' || true
echo
grep '"event": "stage"' runs/E_full_01.jsonl | grep -o '"at_s": [0-9.]*' | tail -n 1 || true
grep -E '^(EXIT|Traceback)' runs/E_full_01.term || true
cat /proc/loadavg
