nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
umask 077
D=/mnt/evo/thsxw/cl1341_first_read_b07
cd "$D"
mkdir probe
cat > probe/run.sh <<'RUN'
#!/bin/bash
# made-up data only, CPU only, nice 19, 60 windows: the final version, with every asking for a label file counted. The entry with the label source of the real read on made-up scenes, the fault cases, the cases of a process that dies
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
export DRESS_PROTO=/home/thsxw/cl131/cl196_womd_stage0/compiled_proto/causal_labels_pb2.py
( one labels rehearsal/labels_try42.py $O/labels
  one scenes rehearsal/dress42.py $O/dress 60 scenes; one set rehearsal/dress42.py $O/dress 60 set 4
  one converted rehearsal/dress42.py $O/dress 60 read converted; one tables rehearsal/dress42.py $O/dress 60 read tables; one same rehearsal/dress42.py $O/dress 60 same ) &
( run plain no_C C_again; one direct rehearsal/direct41.py $B $B/plain_01/root $B/direct_01; dies state25 sealed ) &
( run by_itself refuse person C_moved; one free_pass rehearsal/free41.py $O/free $B site pass; one free_stop rehearsal/free41.py $O/free2 $B site asks opens refuse ) &
( run F_moved F_again let_again let_once ) &
( dies state25 c_pass changed spare ) &
( dies state26 waits whole asks_late ) &
( dies state26 completed broken ) &
wait
uptime; date "+%F %T"; echo finished > $O/FINISHED
RUN
tmux -L cl1341b07 -f /dev/null new-session -d -s b07 "bash probe/run.sh $D 2>&1 | tee probe/console.txt"
sleep 8
tmux -L cl1341b07 ls
cat probe/console.txt
