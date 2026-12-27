set -euo pipefail
test "$(hostname)" = newslab-server133
test "$(id -un)" = thsxw
J=/mnt/p5plus/thsxw/cl1255_dense08_replay
date -Is
cd "$J"
echo '320388fed16d3139df02ac808ad40bc0ffc6c0eaadd2ab5717739f914f5fd81c  job.sha256' | sha256sum -c -
sha256sum -c job.sha256
test ! -e job.log
test ! -e tmp
test ! -e output
if tmux has-session -t =cl1255_dense08 2>/dev/null;then exit 9;fi
nice -n 19 sha256sum -c --quiet original.sha256
echo MATCH 26315
gpu=$(nvidia-smi -i 0 --query-gpu=uuid,memory.free --format=csv,noheader,nounits)
echo "$gpu"
test "${gpu%%,*}" = GPU-d009f623-6933-aef3-659f-46d609b322b8
test "${gpu##* }" -ge 4927
date -Is
tmux new-session -d -s cl1255_dense08 -c "$J" 'set -C; bash run.sh >job.log 2>&1'
tmux list-panes -t cl1255_dense08 -F '#S #{pane_pid}'
