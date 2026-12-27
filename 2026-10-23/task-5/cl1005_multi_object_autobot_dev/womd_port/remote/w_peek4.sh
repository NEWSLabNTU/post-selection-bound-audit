W=/home/thsxw/cl131/cl1005_multiobj/womd
date -Iseconds
ls -la $W/free_v3
echo "== FREE.json"; cut -c1-400 $W/free_v3/FREE.json | head -200
echo "== events"; tail -5 $W/free_v3/*.jsonl 2>/dev/null | cut -c1-600
echo "=== state end"
