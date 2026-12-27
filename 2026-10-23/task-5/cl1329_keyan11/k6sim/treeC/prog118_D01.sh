# Read-only progress of my full-size tree D timing run on 118. Optionally waits up to 540 s for it to leave.
cd /home/thsxw/k11_k6sim
timeout 540 tail --pid=2230074 -f /dev/null || true
date +%Y-%m-%dT%H:%M:%S%z
ps -o pid=,etimes=,cputimes=,rss=,stat= -p 2230074 || echo "process gone"
grep -c '"event": "stage"' runs/D_full_01.jsonl || true
grep '"event": "stage"' runs/D_full_01.jsonl | grep -o '"stage": "[a-z_]*"' | tr '\n' ' ' || true
echo
grep '"event": "stage"' runs/D_full_01.jsonl | grep -o '"at_s": [0-9.]*' | tail -n 1 || true
grep -E '^(EXIT|Traceback)' runs/D_full_01.term || true
cat /proc/loadavg
