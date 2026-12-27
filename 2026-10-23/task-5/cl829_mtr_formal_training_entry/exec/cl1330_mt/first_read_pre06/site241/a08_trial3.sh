nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
umask 077
D=/mnt/evo/thsxw/cl1346_pre06_a01
cd $D
[ -s KEPT_06.npz ]; [ ! -e trial_3 ]; [ ! -e run_trial_3.sh ]
cat > run_trial_3.sh <<'RUN'
#!/bin/bash
umask 077
cd "$1"
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null
export CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
date "+%F %T"
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s rehearsal/try53.py KEPT_06.npz trial_3 8 fit cal1,across,.9,60,.2,A cal1,across,.45,30,.1,A \
  cal1,across,.45,30,.1,B cal1,across,.45,30,.1,AB cal1,across,.45,30,.2,B cal1,across,.45,30,.2,AB cal1,across,.9,60,.2,B cal1,across,.9,60,.2,AB
date "+%F %T"; echo finished > FINISHED_3
RUN
tmux -L cl1346a02 -f /dev/null new-session -d -s try3 "bash run_trial_3.sh $D 2>&1 | tee console_3.txt"
sleep 8; tmux -L cl1346a02 ls; cat console_3.txt; free -g | sed -n 2p; grep across console.txt | cut -c1-300
