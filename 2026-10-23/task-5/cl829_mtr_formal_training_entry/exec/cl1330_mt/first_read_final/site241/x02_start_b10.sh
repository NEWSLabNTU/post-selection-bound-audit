cd "$D"
mkdir probe
cat > probe/run.sh <<'RUN'
#!/bin/bash
# made-up data only, CPU only, nice 19, 60 windows: the watch instruction walked with its own line and its own two tools, both changed once more after b09; the program is the one of b07 and b08
umask 077
cd "$1"
taskset -pc 8-23 $$ > /dev/null      # S5 is bound to 0, 1 and 3
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
B=$PWD/probe/base; O=$PWD/probe
one() { n=$1; shift; nice -n 19 $P -B -s "$@" > $O/$n.txt 2>&1; echo "$n rc $? | $(tail -1 $O/$n.txt | cut -c1-150) | $(date +%T)"; }
date "+%F %T"; uptime
one programs rehearsal/programs41.py; head -1 $O/programs.txt
one prepare rehearsal/run_generated41.py $B 60 4 check
printf '{"root": "%s/set", "n": 60}' "$B" > $B/generated.json
one watch rehearsal/watch_try42.py $B WATCH_MTR_WOMD_FIRST_READ_20261224.md night
uptime; date "+%F %T"; echo finished > $O/FINISHED
RUN
tmux -L cl1341b10 -f /dev/null new-session -d -s b10 "bash probe/run.sh $D 2>&1 | tee probe/console.txt"
sleep 8
tmux -L cl1341b10 ls
cat probe/console.txt
