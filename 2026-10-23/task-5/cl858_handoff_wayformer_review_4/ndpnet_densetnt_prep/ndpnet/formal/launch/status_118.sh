set -eu
OUT=/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07
date --iso-8601=seconds
for file in "$OUT"/supervisor.pid "$OUT"/20261006.pid "$OUT"/20261007.pid; do
    if test -r "$file"; then
        pid=$(cat "$file")
        echo "$file $pid"
        ps -p "$pid" -o pid,ppid,lstart,state,comm || true
    fi
done
tail -n 5 "$OUT/supervisor.log"
for seed in 20261006 20261007; do
    if test -r "$OUT/$seed.log"; then
        tail -n 4 "$OUT/$seed.log"
        grep 'ADAMW_UPDATED' "$OUT/$seed.log" | tail -n 1 || true
    fi
done
