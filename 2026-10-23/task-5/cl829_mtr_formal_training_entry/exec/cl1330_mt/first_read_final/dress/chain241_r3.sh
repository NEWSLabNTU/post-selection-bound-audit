#!/bin/bash
# The label-free pass on the twelve real ledgers, started when the last ledger is accepted. Runs in tmux on 241, needs nobody. Everything of mine stays off the
# cores 0, 1 and 3 that S5 is bound to; govern241_r3.py slows the reading while S5 gets less of them. A file WAIT_CHAIN in the folder keeps it from starting.
# Supersedes chain241_r2.sh (kept): the program counts every asking for a label file and notes it at once; only seed41.py and labels41.py are other files than in the program whose look at the real
# bindings and past ended at 00:51 on 2026-12-24 (mtr_womd_label_free_2/known.txt), so that look is not repeated: the two code folders are compared instead, and the text of known() and ready(), which did that look, letter by letter.
# Usage: chain241_r3.sh <folder made by make_free41.py> <sha256 of its RELEASE.json> <code folder> <folder of the 60-window run of the same program> <folder of the cases that did not start there> <code folder of the look at the bindings> <its folder>
H=$1; PIN=$2; CODE=$3; B=$4; C=$5; OLD=$6; K=$7
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
T=/home/thsxw/cl1341_mtr_ledgers_from139_20261223/admin
cd "$H" || exit 9
umask 077
taskset -pc 8-23 $$ > /dev/null
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=
say() { echo "$(date '+%F %T') $*"; }
say "waits for the 60-window run"
until [ -e "$B/probe/FINISHED" ] && [ -e "$C/probe/FINISHED" ]; do sleep 5; done
diff -rq "$B/code" "$CODE" && diff -rq "$C/code" "$CODE" || { say "the 60-window runs were made with another program"; exit 7; }
[ "$(grep -c ' rc 0 ' "$C/probe/console.txt")" = "$(grep -c ' rc ' "$C/probe/console.txt")" ] || { say "a case of the 60-window run failed"; exit 7; }
for n in $(grep ' rc ' "$B/probe/console.txt" | grep -v ' rc 0 ' | cut -d' ' -f1); do
  grep -q "^$n rc 0 " "$C/probe/console.txt" || { say "a case of the 60-window run failed: $n"; exit 7; }
done
say "60 windows: $(cat "$B/probe/console.txt" "$C/probe/console.txt" | grep ' rc 0 ' | cut -d' ' -f1 | sort -u | wc -l) cases with rc 0, none without"
grep -q "past accepted for windows 5858 of 5858" "$K/known.txt" || { say "the bindings or the past were not accepted"; exit 6; }
d=$(diff -rq "$OLD" "$CODE" | grep -v SUPERSEDED.txt)
[ "$d" = "Files $OLD/labels41.py and $CODE/labels41.py differ
Files $OLD/seed41.py and $CODE/seed41.py differ" ] || { say "more than two files are other than in the program that looked at the bindings: $d"; exit 5; }
part() { sed -n '/^    def known(self)/,/^    def scan(self, rows)/p' "$1/labels41.py" > "part_$2.txt"; sha256sum < "part_$2.txt" | cut -c1-64; }
a=$(part "$OLD" old); b=$(part "$CODE" new)
[ "$a" = "$b" ] && [ "$(grep -c 'def known\|def ready\|def scan' part_new.txt)" = 3 ] || { say "known() or ready() is other than in the program that looked at the bindings"; exit 5; }
say "bindings: seen by the same known() and ready() $a, $(head -1 "$K/known.txt")"
say "waits for the eight ledgers"
until [ "$(ls $T/ACCEPTED_0*.json 2>/dev/null | wc -l)" = 8 ]; do
  if grep -q " EXIT " /home/thsxw/cl1341_transfer_code/receive_r4.log; then sleep 30; [ "$(ls $T/ACCEPTED_0*.json 2>/dev/null | wc -l)" = 8 ] && break; say "the receiver has ended without the eighth"; exit 8; fi
  sleep 30
done
until [ ! -e WAIT_CHAIN ]; do sleep 5; done
say "eight accepted; free on /home $(df --output=avail -BG /home | tail -1)"
echo 1 > PACE
nice -n 19 $P -u -IB govern241_r3.py "$H/PACE" 3 3 110 40 2099191 2099192 2099193 > govern.log 2>&1 &
export FIRST_READ_PACE="$H/PACE"
nice -n 19 $P -B -s "$CODE/parent41.py" "$H/RELEASE.json" "$PIN" check; rc=$?; say "check rc $rc"
if [ $rc = 0 ]; then
  sync; cat /proc/loadavg
  nice -n 19 $P -B -s "$CODE/parent41.py" "$H/RELEASE.json" "$PIN" prelabel; rc=$?; say "prelabel rc $rc"
fi
touch STOP_GOVERN
say "FINISHED rc $rc"
