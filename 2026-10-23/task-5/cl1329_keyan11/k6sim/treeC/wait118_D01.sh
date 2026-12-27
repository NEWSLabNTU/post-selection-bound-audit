# Wait (read-only) until my tree D timing process 2230074 leaves, then show the compact end of its log.
set +e
tail --pid=2230074 -f /dev/null
cd /home/thsxw/k11_k6sim
date +%Y-%m-%dT%H:%M:%S%z
grep '"event": "cache"' runs/D_full_01.jsonl | sed -E 's/, "status": \{[^}]*\}//' | cut -c1-500
grep '"event": "stage"' runs/D_full_01.jsonl | sed -E 's/, "status": \{[^}]*\}//' | grep -vE '"inside": \{\}' | cut -c1-1200
grep -E '"event": "(group|memory|end)"' runs/D_full_01.jsonl | cut -c1-3500
grep '"cells"' runs/D_full_01.jsonl | sha256sum
grep '"cells"' runs/C_full_01.jsonl | sha256sum
tail -n 2 runs/D_full_01.term | cut -c1-400
cat /proc/loadavg
exit 0
