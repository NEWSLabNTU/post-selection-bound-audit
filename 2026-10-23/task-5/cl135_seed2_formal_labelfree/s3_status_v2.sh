nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
C=/home/thsxw/cl131/formal_s20261007
p=$(cat $C/cache_v2.pid)
if ps -p $p > /dev/null; then echo "RUNNING"; ps -o pid,etime,stat --ppid $p | head -3; ps -eo pid,etime,rss,args | grep "cl131.cache_build --out $C/cache_v2" | grep -v grep | cut -c1-60; else echo "NOT_RUNNING"; fi
echo "windows=$(wc -l < $C/cache_v2/WINDOWS.jsonl 2>/dev/null)"
echo "cached=$(grep -c '"status":"cached"' $C/cache_v2/WINDOWS.jsonl 2>/dev/null) t1_fail=$(grep -c '"status":"t1_fail"' $C/cache_v2/WINDOWS.jsonl 2>/dev/null)"
grep -l '"t1_centers":"native"' $C/cache_v2/w/*.json 2>/dev/null | wc -l | sed 's/^/native_fallback_so_far=/'
ls -la --time-style=full-iso $C/cache_v2.log $C/cache_v2/WINDOWS.jsonl 2>/dev/null | cut -c40-
grep -v "^Warning: object type" $C/cache_v2.log | tail -3
if ! ps -p $p > /dev/null; then echo "== rc file"; cat $C/cache_v2.rc 2>&1; echo "== time -v"; cat $C/cache_v2.time 2>&1; echo "== uptime"; uptime; echo "== free"; free -b; echo "== log tail raw"; tail -c 3000 $C/cache_v2.log | grep -v "^Warning: object type"; fi
echo === end
