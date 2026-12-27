nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
umask 077
D=/home/thsxw/cl829_mtr_first_read_trial_a02
cd "$D"
mkdir full
cat > full/run.sh <<'RUN'
#!/bin/bash
# the whole entry on a made-up set of the full size: 5,858 windows, 3,150,786 actions; CPU only, nice 19
umask 077
cd /home/thsxw/cl829_mtr_first_read_trial_a02
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
others() { ps -u thsxw -o pid=,etimes=,cputimes=,rss=,args= | grep -a "cl1330_ndp" | grep -v grep | cut -c1-150; }
date '+%F %T'; uptime; free -m | sed -n 2p; others > full/others_before.txt
nice -n 19 $P -B -s rehearsal/run_generated41.py $PWD/full/base 5858 6 all > full/run.txt 2>&1; echo "run rc $?"
date '+%F %T'; uptime; free -m | sed -n 2p; others > full/others_after.txt
echo finished > full/FINISHED
RUN
tmux -L mtrfrA02 -f /dev/null new-session -d -s a02 "bash full/run.sh | tee full/console.txt"
sleep 5
tmux -L mtrfrA02 ls
cat full/console.txt
