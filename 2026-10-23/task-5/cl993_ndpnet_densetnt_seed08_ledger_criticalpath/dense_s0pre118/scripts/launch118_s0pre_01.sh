nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1076 on 118: start the two jobs in two new tmux sessions (GPU job: dry run, smoke, full S0; CPU job: checks P T U K D).
set -eu
J=/home/thsxw/dense_s0pre118_20261213
echo "START $(date -Is)"
test -e "$J/code/s0pre_job.sh"; test ! -e "$J/job.log"; test ! -e "$J/checks.log"
for s in dense_s0pre118 dense_s0pre118_checks; do if tmux has-session -t "=$s" 2>/dev/null; then echo "REFUSED: session $s exists"; exit 1; fi; done
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
tmux new-session -d -s dense_s0pre118 "bash $J/code/s0pre_job.sh $J > $J/job.log 2>&1"
tmux new-session -d -s dense_s0pre118_checks "bash $J/code/checks_job.sh $J > $J/checks.log 2>&1"
sleep 40
tmux ls
cut -c1-260 "$J/job.log"; echo "== checks"; cut -c1-260 "$J/checks.log"
echo "END $(date -Is)"
