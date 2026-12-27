nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
# 243, READ-ONLY, research 11: state of my own replay chain.
D=/mnt/disk1/thsxw/k11_ndp_replay_20261219
date -Is; cat /proc/loadavg; grep MemAvailable /proc/meminfo
nvidia-smi --query-compute-apps=pid,used_memory,process_name --format=csv,noheader
tmux -S $D/tmux list-panes -F 'pane #{pane_pid} dead=#{pane_dead}' 2>&1
cat $D/chain.log
echo "#### tests"; grep -v '^ok' $D/tests.txt | cut -c1-600
echo "#### rehearsal"; cut -c1-420 $D/rehearsal_02.log 2>/dev/null
echo "#### real"; cut -c1-1500 $D/real.log 2>/dev/null
for t in $D/real/runs/*/timing.jsonl; do [ -f "$t" ] && echo "$t windows $(grep -c window_setup $t)"; done
date -Is
