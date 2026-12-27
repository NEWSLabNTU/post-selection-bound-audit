set -eu
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
date -Is
hostname
id -un
tmux list-panes -a -F '#S #{pane_pid} #{pane_current_command} #{pane_dead}'|grep -E '^cl1180_n1 |^cl1187_switch '
head -2 switch_n2_06.log
tail -2 switch_n2_06.log
ps -u "$(id -u)" -o pid,ppid,pgid,stat,etime,args | grep -E '(switch_n2_06.sh|code/runner.py|cl1180_ndpnet_n1zero243/code/n0_ledger_r5.py)'|grep -v 'grep -E'
sha256sum SUMS switch_n2_06/SUMS code/{runner,check_zero,n0_ledger_r5,total_zero}.py switch_n2_06/{config_N2_06.json,switch_n2_06.sh}
sha256sum -c --quiet SUMS
(cd switch_n2_06;sha256sum -c --quiet SUMS)
find runs done checks totals -name '*N2_20261006*'|wc -l
test ! -e YIELD && test ! -e switch_n2_06/START_OK && test ! -e totals/N1_20261006.json && echo WAIT_ONLY
nvidia-smi --query-gpu=uuid,memory.free,utilization.gpu --format=csv
date -Is
