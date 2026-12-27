# Read-only progress of my tree B full-size timing run on 118 (after the waiter's connection was reset).
set +e
cd /home/thsxw/k11_k6sim
date +%Y-%m-%dT%H:%M:%S%z
pgrep -u "$(id -u)" -af 'k6synth_01.py treeB runs/B_full_02.jsonl' | cut -c1-160
tmux ls 2>/dev/null | cut -c1-120
wc -l runs/B_full_02.jsonl
grep -E '"event": "(cache|stage|group|end)"' runs/B_full_02.jsonl | sed -E 's/"inside": \{[^}]*\}, //' | cut -c1-260
tail -n 2 runs/B_full_02.term | cut -c1-200
cat /proc/loadavg
grep MemAvailable /proc/meminfo
exit 0
