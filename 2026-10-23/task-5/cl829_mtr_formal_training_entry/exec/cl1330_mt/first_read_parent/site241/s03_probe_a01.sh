nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
umask 077
D=/home/thsxw/cl829_mtr_first_read_trial_a01
cd "$D"
mkdir probe
cat > probe/run.sh <<'RUN'
#!/bin/bash
# small made-up set on this host: the entry, its fault cases, and the separate route; CPU only, nice 19
umask 077
cd /home/thsxw/cl829_mtr_first_read_trial_a01
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
B=$PWD/probe/base
date '+%F %T'
nice -n 19 $P -B -s rehearsal/run_generated41.py $B 60 2 check > probe/prepare.txt 2>&1; echo "prepare rc $?"
printf '{"root": "%s/set", "n": 60}' "$B" > $B/generated.json
for k in plain refuse person; do nice -n 19 $P -B -s rehearsal/run41.py $B $k > probe/$k.txt 2>&1; echo "$k rc $? $(tail -1 probe/$k.txt) $(date +%T)"; done &
for k in by_itself no_C spent parents; do nice -n 19 $P -B -s rehearsal/run41.py $B $k > probe/$k.txt 2>&1; echo "$k rc $? $(tail -1 probe/$k.txt) $(date +%T)"; done &
wait
nice -n 19 $P -B -s rehearsal/direct41.py $B $B/plain_01/root $B/direct_01 > probe/direct.txt 2>&1; echo "direct rc $? $(tail -1 probe/direct.txt) $(date +%T)"
echo finished > probe/FINISHED
RUN
tmux -L mtrfrA01 -f /dev/null new-session -d -s a01 "bash probe/run.sh | tee probe/console.txt"
sleep 8
tmux -L mtrfrA01 ls
cat probe/console.txt probe/prepare.txt
