# CL715 s29 (read-only, writes nothing): for seed 20261008, when the shards of named windows were written, relative to the other
# user's process arriving on GPU0 (22:33:54, s25) and the relaunch (01:02:55). Windows: the flipped action's window (K0b) and the
# two windows holding the largest m (K0 top 10). Also the count of shards written before 22:33:54. Reads only this task's dir.
S=/home/thsxw/cl131/cl715_batch_shape/b/s20261008
for w in '2021.06.10.17.18.58_veh-26|1623362309986539|ego' '2021.09.20.17.42.50_veh-08|1632161010000014|ego' \
         '2021.05.13.17.53.42_veh-35|1620932265000377|ego'; do
  f=$(grep -F "\"window_id\":\"$w\"" $S/ledger/LEDGER.jsonl | grep -o '"file":"[^"]*"' | cut -d'"' -f4)
  echo "$w file=$f written=$(stat -c %y $S/ledger/$f 2>/dev/null | cut -c1-19)"
done
T=$(date -d '2026-11-28 22:33:54' +%s)
echo "shards written before 22:33:54: $(for f in $S/ledger/w/*; do [ $(stat -c %Y $f) -lt $T ] && echo x; done | wc -l) of $(ls $S/ledger/w | wc -l)"
echo "=== end"
