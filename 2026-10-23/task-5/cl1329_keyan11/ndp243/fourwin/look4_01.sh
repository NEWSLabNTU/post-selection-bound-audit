nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
# 243, READ-ONLY, research 11: state of my own four-window chain.
D=/mnt/disk1/thsxw/k11_ndp_fourwin_20261219
date -Is; cat /proc/loadavg
tmux -S $D/tmux list-panes -F 'pane #{pane_pid} dead=#{pane_dead}' 2>&1
cat $D/chain.log
echo "#### tests"; cut -c1-420 $D/tests_01.log
for s in s18 s17; do [ -f $D/$s.log ] && echo "#### $s" && cut -c1-1500 $D/$s.log; done
echo "#### tables"; cut -c1-300 $D/tables.log 2>/dev/null | head -40
date -Is
