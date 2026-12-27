# How `tmux has-session -t NAME` treats names that only begin with NAME.  A tmux server of its own (-L), with sessions that sleep and end by themselves.
nvidia-smi --query-gpu=index,memory.used --format=csv
tmux -V
T="tmux -L c58_prefix_test"
ask() { $T has-session -t "$1" 2>/dev/null && echo "ASK [$1] found" || echo "ASK [$1] not found"; }
$T new-session -d -s x_s07_main_first_2_start "sleep 12"
echo "one session whose name begins with x_s07_main"; ask x_s07_main; ask =x_s07_main
$T new-session -d -s x_s07_main_first_3_resume "sleep 12"
echo "two such sessions"; ask x_s07_main; ask =x_s07_main
sleep 14
$T ls 2>&1
date '+%F %T %z'
