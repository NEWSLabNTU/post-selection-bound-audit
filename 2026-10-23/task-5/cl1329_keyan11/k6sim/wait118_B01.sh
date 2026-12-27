# Wait (read-only) until the timing process 825568 leaves, then show the compact end of its log.
set +e
tail --pid=825568 -f /dev/null
cd /home/thsxw/k11_k6sim
date +%Y-%m-%dT%H:%M:%S%z
grep -c . runs/B_full_01.jsonl
grep -E '"event": "(group|memory|end)"' runs/B_full_01.jsonl | cut -c1-6000
tail -n 3 runs/B_full_01.term | cut -c1-600
cat /proc/loadavg
exit 0
