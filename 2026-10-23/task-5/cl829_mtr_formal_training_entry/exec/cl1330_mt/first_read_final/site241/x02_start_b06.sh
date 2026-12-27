nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
umask 077
D=/mnt/evo/thsxw/cl1341_first_read_b06
cd "$D"
mkdir probe
cat > probe/run.sh <<'RUN'
#!/bin/bash
# made-up data only, CPU only, nice 19, 60 windows: every parent case once more with the final checks of rehearsal/run41.py; the program itself is the one of b05
umask 077
cd "$1"
taskset -pc 8-23 $$ > /dev/null      # S5 is bound to 0, 1 and 3
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
B=$PWD/probe/base; O=$PWD/probe
one() { n=$1; shift; nice -n 19 $P -B -s "$@" > $O/$n.txt 2>&1; echo "$n rc $? | $(tail -1 $O/$n.txt | cut -c1-150) | $(date +%T)"; }
run() { for k in "$@"; do one $k rehearsal/run41.py $B $k; done; }
dies() { f=$1; shift; for k in "$@"; do one ${f}_$k records/$f.py . $B/generated.json $B $k; done; }
date "+%F %T"; uptime
one programs rehearsal/programs41.py; head -1 $O/programs.txt
one prepare rehearsal/run_generated41.py $B 60 4 check
printf '{"root": "%s/set", "n": 60}' "$B" > $B/generated.json
( run plain no_C C_again C_moved ) &
( run by_itself refuse person let_once ) &
( run F_moved F_again let_again ) &
wait
uptime; date "+%F %T"; echo finished > $O/FINISHED
RUN
tmux -L cl1341b06 -f /dev/null new-session -d -s b06 "bash probe/run.sh $D 2>&1 | tee probe/console.txt"
sleep 8
tmux -L cl1341b06 ls
cat probe/console.txt
