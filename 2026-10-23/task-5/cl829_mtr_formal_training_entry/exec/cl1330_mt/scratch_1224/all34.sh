# every stream of records/final34.sh, five side by side; what leans on finished runs comes last
N=D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224; F=D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_s_donor/records/final34.sh
export FRESH=$1
go() { k=$1; shift; bash $F "$@" > $N/logs/$FRESH-$k.log 2>&1; }
export -f go; export N F
mkdir -p $N/logs
printf '%s\n' "b1 b1" "o1 o1" "b3 b3" "c1 c1" "e1 e1" "e3 e3" "e2 e2" "c2 c2" "d d" "b2 b2" "f1 f1" "f2 f2" "i i" "j j" "k k" "l l" "g g" "a2 a2" "a3 a3" "a4 a4" "a1 a1" "m0 m0" "n1 n1" "n2 n2" "m1 m waits" "m2 m whole" "m3 m completed" "m4 m asks_late" "m5 m broken" "m6 m differs" "m7 m first" "m8 m in_again" "m9 m no_state" "m10 m not_whole" | xargs -P 5 -I{} bash -c 'go {}'
V=$N/w/run41/v2; run=$(ls -d $V/plain_* | grep -v plain_13 | tail -1)/root
mkdir -p $N/sd/pair_$FRESH/plain/root; cp -r $run/admin $N/sd/pair_$FRESH/plain/root/
printf '%s\n' "p p" "o2 o2" "h h $run" "q q $run" | xargs -P 4 -I{} bash -c 'go {}'
date; echo ALL OVER
