nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1161 section 1, read only: the waiter's file name pattern against the zero job's own record of finished shards. Writes nothing.
Z=/home/thsxw/dense_n1zero118_20261213; W=/home/thsxw/cl1147_118_abd/code/waiter.sh
echo "NOW $(date -Is)"; sha256sum "$W"; grep -n "^done36" "$W"
pattern=$(ls "$Z/done" | grep -c '_s[0-9][0-9]$')                                                        # observed: the waiter's own expression
logged=$(grep -h 'SHARD_CHECK ' "$Z/job.log" | grep ' rc=0 ' | sed 's/.*SHARD_CHECK \([^ ]*\) rc=0 .*/\1/' | sort -u)   # expected: shards whose check passed, from the job's log
expected=$(printf '%s\n' "$logged" | grep -c .)
names=$(ls "$Z/done" | grep '_s[0-9][0-9]$' | sort -u)
echo "PATTERN_COUNT $pattern"; echo "EXPECTED_COUNT $expected"; [ "$names" = "$logged" ] && echo "NAMES same" || echo "NAMES differ"
[ "$pattern" = "$expected" ] && [ "$pattern" -gt 0 ] && echo "PRECHECK EQUAL_AND_NOT_ZERO" || echo "PRECHECK NOT_MET"
echo "-- done folder"; ls -l --time-style=full-iso "$Z/done"; echo "-- other checks in the log"; grep -c 'SHARD_CHECK ' "$Z/job.log"; grep 'SHARD_CHECK ' "$Z/job.log" | grep -v ' rc=0 ' | cut -c1-200
ls -la /home/thsxw/cl1147_118_abd; tmux ls; df -B1 --output=avail,target / /mnt/renegade; echo "NOW $(date -Is)"
