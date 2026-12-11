nvidia-smi -L
set -eu
date -Ins
task=/tmp3/thsxw_cl722_mtr_trial_20261128
test -f "$task/prepare_ops_launch_pid.txt"
pid=$(cat "$task/prepare_ops_launch_pid.txt")
if test -f "$task/prepare_ops_terminal.txt"; then
    printf 'TERMINAL '; cat "$task/prepare_ops_terminal.txt"
else
    printf 'PENDING launcher_pid=%s\n' "$pid"
fi
ps -p "$pid" -o pid=,ppid=,etime=,stat=,ni=,comm= || :
tail -n 60 "$task/prepare_ops.log"
date -Ins
