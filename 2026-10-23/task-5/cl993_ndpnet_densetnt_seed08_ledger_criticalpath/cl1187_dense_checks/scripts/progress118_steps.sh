nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# Read only: how far each running check step is.
J=/home/thsxw/dense_checks118_20261214; date -Is; grep -v ' SHARD_START ' $J/job.log | tail -12 | cut -c1-330; ls $J; ls $J/shards 2>/dev/null | head -3; ls -la --time-sort=yes $J/runs 2>/dev/null | head -5
for f in $(ls -t $J/*/*.log $J/*/*/*.log 2>/dev/null | grep -v tests | head -14); do echo "$f $(wc -l < $f) $(tail -1 $f | cut -c1-150)"; done
head -2 $J/lists/LIST; ls $J/lists | head -4; wc -l $J/lists/c000* $J/lists/c001* 2>/dev/null | head
