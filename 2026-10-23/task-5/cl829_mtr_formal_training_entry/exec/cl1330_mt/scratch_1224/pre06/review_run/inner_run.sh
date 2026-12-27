#!/bin/bash
# The run before 06 (mainline's note 6bcb8c2f, section 2): pinned programs 43617e0a, the real ledgers, two made-up truths, each prelabel and 20261006. No label is opened.
umask 077
cd "$1"
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
L=/mnt/evo/thsxw/cl1346_pre06_a01
export CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 FIRST_READ_PACE=$PWD/pace
date "+%F %T"
# a quick look at the very truths of this run; whatever it shows, the name and the four numbers stay
nice -n 19 $P -B -s rehearsal/try53.py $L/KEPT_06.npz $PWD/quick 2 fit "$2,AB" "$2,none"
nice -n 19 $P -B -s rehearsal/pre06_53.py make $L/RELEASE_LABEL_FREE.json $L/KEPT_06.npz $PWD/run "$2" || exit 1
for w in planted blank; do nice -n 19 ionice -c 2 -n 4 $P -B -s rehearsal/pre06_53.py go $PWD/run $w > go_$w.txt 2>&1 & done
wait
cat go_planted.txt go_blank.txt
nice -n 19 $P -B -s rehearsal/read53.py $PWD/run $L/KEPT_06.npz $PWD/NUMBERS.json 2>&1 | tee READ.txt
date "+%F %T"; echo finished > FINISHED
