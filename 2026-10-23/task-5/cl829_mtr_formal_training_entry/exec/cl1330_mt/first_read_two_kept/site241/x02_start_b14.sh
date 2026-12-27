cd "$D"
mkdir probe
cat > probe/run.sh <<'RUN'
#!/bin/bash
# made-up data only, CPU only, nice 19, 60 windows: the version that keeps the choice of S_donor (owner, 12-24 22:42), every case of b07 once more, its records against those of b07 (the delivered program),
# the column itself, the joint step with one seed that passes; beside it the made-up set of the full size for the walk that comes after the list of programs is settled
umask 077
cd "$1"
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null      # my eight cores (owner, 12-24 10:49)
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
B=$PWD/probe/base; O=$PWD/probe; OLD=/mnt/evo/thsxw/cl1341_first_read_b07/probe
one() { n=$1; shift; nice -n 19 $P -B -s "$@" > $O/$n.txt 2>&1; echo "$n rc $? | $(tail -1 $O/$n.txt | cut -c1-150) | $(date +%T)"; }
run() { for k in "$@"; do one $k rehearsal/run41.py $B $k; done; }
dies() { f=$1; shift; for k in "$@"; do one ${f}_$k records/$f.py . $B/generated.json $B $k; done; }
date "+%F %T"; uptime
one programs rehearsal/programs41.py; head -1 $O/programs.txt
one prepare rehearsal/run_generated41.py $B 60 4 check
printf '{"root": "%s/set", "n": 60}' "$B" > $B/generated.json
for f in $B/set/index/*.json; do cmp $f $OLD/base/set/index/$(basename $f) && echo "same data as b07: $(basename $f)"; done 2>&1 | tail -4
export DRESS_PROTO=/home/thsxw/cl131/cl196_womd_stage0/compiled_proto/causal_labels_pb2.py
( one labels rehearsal/labels_try42.py $O/labels
  one scenes rehearsal/dress42.py $O/dress 60 scenes; one set rehearsal/dress42.py $O/dress 60 set 4
  one converted rehearsal/dress42.py $O/dress 60 read converted; one tables rehearsal/dress42.py $O/dress 60 read tables; one same rehearsal/dress42.py $O/dress 60 same ) &
( run plain; one donor rehearsal/donor_try44.py $B $B/plain_01/root $OLD/base/plain_01/root $O/donor
  run no_C C_again; one direct rehearsal/direct41.py $B $B/plain_01/root $B/direct_01; dies state25 sealed ) &
( run by_itself refuse person C_moved; one free_pass rehearsal/free41.py $O/free $B site pass; one free_stop rehearsal/free41.py $O/free2 $B site asks opens refuse ) &
( run F_moved F_again let_again let_once ) &
( dies state25 c_pass changed spare; dies state26 completed broken ) &
( dies state26 waits whole asks_late ) &
( one one_set rehearsal/one_passes45.py set $O/one 60 1; one one_passes rehearsal/one_passes45.py run $O/one 60 ) &
wait
one with_without rehearsal/with_without44.py $B $OLD/base plain_01 no_C_01 C_again_01 by_itself_01 person_01 C_moved_01 F_moved_01 F_again_01 let_again_01 let_once_01
one with_without_dress rehearsal/with_without44.py $O/dress $OLD/dress read_converted read_tables
uptime; date "+%F %T"; echo finished > $O/FINISHED
RUN
tmux -L cl1344b14 -f /dev/null new-session -d -s b14 "bash probe/run.sh $D 2>&1 | tee probe/console.txt"
sleep 5
tmux -L cl1344b14 ls
cat probe/console.txt
ls /mnt/evo/thsxw/cl1341_first_read_b07/probe/base | tr '\n' ' '; head -1 /mnt/evo/thsxw/cl1341_first_read_b07/probe/programs.txt
