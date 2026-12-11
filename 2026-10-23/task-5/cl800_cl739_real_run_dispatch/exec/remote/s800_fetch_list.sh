nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
# CL800 step 5 pre-fetch listing (read-only): counts and sizes by extension under real_v13/, outside code/; no content read.
set -u
D=/home/thsxw/cl131/planted_signal_cl739/real_v13
echo "DATE $(date -Iseconds)"
cd $D
find . -path ./code -prune -o -type f -print | awk -F/ '{n=$NF; e=(index(n,".")?n:"(none)"); sub(/^.*\./,"",e); print e}' | sort | uniq -c | sed 's/^/EXT /'
for e in npy json csv log txt md jsonl stdout stderr partial tar; do s=$(find . -path ./code -prune -o -type f -name "*.$e" -print0 | du -cb --files0-from=- 2>/dev/null | tail -1 | cut -f1); echo "SIZE $e ${s:-0}"; done
echo "SIZE total_excl_code $(du -sb --exclude=./code . | cut -f1)"
find . -path ./code -prune -o -type f ! -name '*.npy' ! -name '*.json' ! -name '*.csv' ! -name '*.log' ! -name '*.txt' ! -name '*.md' ! -name '*.jsonl' -print | head -40 | sed 's/^/OTHER /'
echo "=== end"
