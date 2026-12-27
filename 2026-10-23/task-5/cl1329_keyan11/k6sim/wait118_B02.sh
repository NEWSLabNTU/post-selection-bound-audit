# Wait (read-only) until my tree B timing process leaves, then show the compact end of its log.
set +e
cd /home/thsxw/k11_k6sim
P=$(pgrep -u "$(id -u)" -f 'k6synth_01.py treeB runs/B_full_02.jsonl' | head -n 1)
if test -n "$P"; then tail --pid=$P -f /dev/null; fi
date +%Y-%m-%dT%H:%M:%S%z
grep '"event": "cache"' runs/B_full_02.jsonl | sed -E 's/, "status": \{[^}]*\}//' | cut -c1-500
grep '"event": "stage"' runs/B_full_02.jsonl | sed -E 's/, "status": \{[^}]*\}//' | grep -vE '"inside": \{\}' | cut -c1-1200
grep -E '"event": "(group|memory|end)"' runs/B_full_02.jsonl | cut -c1-3500
for f in B_full_02 C_full_01 D_full_01 E_full_01; do echo "$f cells $(grep -c '"cells"' runs/$f.jsonl) $(grep '"cells"' runs/$f.jsonl | sha256sum)"; done
tail -n 1 runs/B_full_02.term | cut -c1-200
cat /proc/loadavg
exit 0
