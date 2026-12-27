# read-only: the log the tmux recorder wfobs_s06_later writes on 241
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
date '+NOW %F %T %z'
tmux ls | grep -E 'wfobs|wfp7_s06_later'
tail -n 40 $W/observer_s06_later_a01/readings.log
echo FETCH_OK
