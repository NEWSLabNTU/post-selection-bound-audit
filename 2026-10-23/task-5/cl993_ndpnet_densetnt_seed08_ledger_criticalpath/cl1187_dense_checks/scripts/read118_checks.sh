nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# Read only: the all-window checks, the deletion and the main rewrite on 118.
J=/home/thsxw/dense_checks118_20261214; M=/home/thsxw/dense_main118_20261214; date -Is; tmux ls
echo "shards done $(grep -c ' kd rc=0 ' $J/job.log) ptu passed $(grep -c ' ptu rc=0 PASS' $J/job.log) bad $(grep -c 'MISMATCH\|BROKEN\| FAIL ' $J/job.log)"; grep ' RATE ' $J/job.log | tail -6; grep ' STEP ' $J/job.log | tail -3 | cut -c1-200; tail -1 $J/job.log | cut -c1-200
echo "deletion: read back $(grep -c READ_BACK $M/cl1188_delete/delete.log) deleted $(grep -c ' DELETED ' $M/cl1188_delete/delete.log)"; tail -2 $M/cl1188_delete/delete.log | cut -c1-260
grep 'SHARD_RC\|SHARD_CHECK' $M/job.log | tail -4 | cut -c1-240; for f in $M/runs/*_s0*/timing.jsonl; do echo "$f $(wc -l < $f)"; done | tail -8; df -B1 --output=avail,target / /mnt/renegade /home/thsxw/labdrive_home | tail -3; cat /proc/loadavg; free -g | sed -n 2p
