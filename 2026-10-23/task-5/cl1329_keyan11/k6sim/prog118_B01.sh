# Read-only progress of the full-size timing run on 118.
cd /home/thsxw/k11_k6sim
date +%Y-%m-%dT%H:%M:%S%z
ps -o pid=,etimes=,cputimes=,rss=,stat= -p 825568 || echo "process gone"
grep -E '"event": "(cache|stage|nested)"' runs/B_full_01.jsonl | sed -E 's/"status": \{[^}]*\}//' | cut -c1-900
grep -E '^(EXIT|Traceback)' runs/B_full_01.term || true
tail -n 2 runs/B_full_01.term | cut -c1-300
cat /proc/loadavg
grep MemAvailable /proc/meminfo
