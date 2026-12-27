# Read-only: per-function totals inside the stages of my own synthetic run logs on 118.
cd /home/thsxw/k11_k6sim
for f in probeC_01 B_full_01; do
  echo "== $f"
  grep '"event": "stage"' runs/$f.jsonl | sed -E 's/, "status": \{[^}]*\}//; s/"at_s": [0-9.e+-]+, "cpu_s": [0-9.e+-]+, "event": "stage", //' | grep -vE '"inside": \{\}' | cut -c1-1100
done
grep '"event": "nested"' runs/B_full_01.jsonl | cut -c1-120
ps -o etimes=,rss= -p 825568 || echo "timing process gone"
cat /proc/loadavg
