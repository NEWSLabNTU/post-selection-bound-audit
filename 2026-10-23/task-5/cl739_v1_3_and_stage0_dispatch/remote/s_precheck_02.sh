nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 step 1b: read-only. Key names of the cache window meta (which field is the window start time).
K=/home/thsxw/cl131/formal_s20261007/cache_v2
M1=$(head -1 $K/WINDOWS.jsonl | sed -n 's/.*"meta_file": *"\([^"]*\)".*/\1/p')
echo "meta=$M1 bytes=$(wc -c < $K/$M1)"
echo "-- all quoted keys followed by a colon (sorted, unique)"
grep -o '"[A-Za-z0-9_]*":' "$K/$M1" | sort | uniq -c
echo "-- tail of the meta (last 3000 chars)"
tail -c 3000 "$K/$M1"
echo
echo "-- keys containing time / start / us / ts across the first 3 metas"
for m in $(head -3 $K/WINDOWS.jsonl | sed -n 's/.*"meta_file": *"\([^"]*\)".*/\1/p'); do
  grep -o '"[A-Za-z0-9_]*\(time\|start\|_us\|stamp\|_ts\|t0\)[A-Za-z0-9_]*": *[^,}]*' "$K/$m" | sed "s|^|$m |"
done
echo "-- cache header of the folder w/ (names only, count)"
ls $K/w | wc -l
date -Iseconds
echo === end
