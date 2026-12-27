nvidia-smi
set -u
D=/home/thsxw/cl788/wfpdiff_cuda_wait
date '+%F %T %z'
echo '== tmux session'
tmux -S "$D/wait.sock" list-sessions
p=$(tmux -S "$D/wait.sock" list-panes -t wfpdiff_wait -F '#{pane_pid}')
echo '== process'
ps -o pid=,ppid=,user=,lstart=,ni=,args= -p "$p"
echo '== log'
cat "$D/wait.log"
echo '== marker and rehearsal folder'
ls -ld "$D/STARTED" /home/thsxw/cl788/wfpdiff_cuda_standin
sha256sum "$D/wait_run.py"
echo '== end'
