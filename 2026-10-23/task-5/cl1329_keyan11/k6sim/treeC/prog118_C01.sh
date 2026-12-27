# Read-only progress of my full-size tree C timing run on 118.
cd /home/thsxw/k11_k6sim
date +%Y-%m-%dT%H:%M:%S%z
ps -o pid=,etimes=,cputimes=,rss=,stat= -p 1934243 || echo "process gone"
grep '"event": "cache"' runs/C_full_01.jsonl | grep -o '"seconds": [0-9.]*'
grep '"event": "nested"' runs/C_full_01.jsonl | cut -c1-90
grep '"event": "stage"' runs/C_full_01.jsonl | sed -E 's/, "status": \{[^}]*\}//' | grep -vE '"inside": \{\}' | cut -c1-1300
grep -E '^(EXIT|Traceback)' runs/C_full_01.term || true
cat /proc/loadavg
grep MemAvailable /proc/meminfo
