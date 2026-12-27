# every stream of records/final36.sh, five side by side; what leans on finished runs comes last. Usage: all36.sh <name of the round>
N=D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224; M=D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt; F=$M/first_read_two_kept/records/final36.sh
export FRESH=$1
go() { k=$1; shift; bash $F "$@" > $N/logs/$FRESH-$k.log 2>&1; }
export -f go; export N F
mkdir -p $N/logs
printf '%s\n' "b1 b1" "o1 o1" "b3 b3" "c1 c1" "e1 e1" "e3 e3" "e2 e2" "c2 c2" "d d" "b2 b2" "s s" "f1 f1" "f2 f2" "i i" "j j" "k k" "l l" "g g" "a2 a2" "a3 a3" "a4 a4" "a1 a1" "m0 m0" "n1 n1" "n2 n2" "m1 m waits" "m2 m whole" "m3 m completed" "m4 m asks_late" "m5 m broken" "m6 m differs" "m7 m first" "m8 m in_again" "m9 m no_state" "m10 m not_whole" | xargs -P 5 -I{} bash -c 'go {}'
V=$N/w/run41/v2; P="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
pairs=$("$P" -B -X utf8 $M/first_read_two_kept/records/pairs49.py $M/first_read_two_kept/code $M/first_read_s_donor/code $V 2> $N/logs/$FRESH-pairs.txt); echo "$pairs" >> $N/logs/$FRESH-pairs.txt
run=$(ls -d $V/plain_* | grep -v plain_13 | tail -1)/root; b=$(basename $(ls -d $V/beside_[0-9]* | tail -1)); old=$(echo "$pairs" | tr ' ' '\n' | grep ^plain_ | cut -d= -f2)
printf '%s\n' "p p" "o2 o2" "h h $run" "q q $run" "r r $run" "u u $pairs" "v v $b=$old" | xargs -P 5 -I{} bash -c 'go {}'
date; echo ALL OVER
