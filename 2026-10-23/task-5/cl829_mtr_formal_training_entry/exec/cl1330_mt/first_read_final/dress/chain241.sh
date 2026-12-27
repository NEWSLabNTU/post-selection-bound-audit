#!/bin/bash
# The label-free pass on the twelve real ledgers, started when the last ledger is accepted. Runs in tmux on 241, needs nobody. Everything of mine stays off the
# cores 0, 1 and 3 that S5 is bound to; govern241_r2.py slows the reading while S5 gets less of them. A file WAIT_CHAIN in the folder keeps it from starting.
# Usage: chain241.sh <folder made by make_free41.py> <sha256 of its RELEASE.json> <code folder> <folder of the 60-window run of the same program>
H=$1; PIN=$2; CODE=$3; B=$4
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
T=/home/thsxw/cl1341_mtr_ledgers_from139_20261223/admin
cd "$H" || exit 9
umask 077
taskset -pc 8-23 $$ > /dev/null
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=
say() { echo "$(date '+%F %T') $*"; }
say "waits for the 60-window run"
until [ -e "$B/probe/FINISHED" ]; do sleep 5; done
[ "$(grep -c ' rc 0 ' "$B/probe/console.txt")" = "$(grep -c ' rc ' "$B/probe/console.txt")" ] || { say "a case of the 60-window run failed"; exit 7; }
echo 60 > PACE
FIRST_READ_PACE="$H/PACE" nice -n 19 $P -B -s known241_r2.py "$CODE" "$B/dress/FACTS_1.json" > known.txt 2>&1; say "known rc $? $(head -1 known.txt)"
grep -q "past accepted for windows 5858 of 5858" known.txt || { say "the bindings or the past were not accepted"; exit 6; }
say "waits for the eight ledgers"
until [ "$(ls $T/ACCEPTED_0*.json 2>/dev/null | wc -l)" = 8 ]; do
  if grep -q " EXIT " /home/thsxw/cl1341_transfer_code/receive_r4.log; then sleep 30; [ "$(ls $T/ACCEPTED_0*.json 2>/dev/null | wc -l)" = 8 ] && break; say "the receiver has ended without the eighth"; exit 8; fi
  sleep 30
done
until [ ! -e WAIT_CHAIN ]; do sleep 5; done
say "eight accepted; free on /home $(df --output=avail -BG /home | tail -1)"
echo 1 > PACE
nice -n 19 $P -u -IB govern241_r2.py "$H/PACE" 3 3 110 40 2099191 2099192 2099193 > govern.log 2>&1 &
export FIRST_READ_PACE="$H/PACE"
nice -n 19 $P -B -s "$CODE/parent41.py" "$H/RELEASE.json" "$PIN" check; rc=$?; say "check rc $rc"
if [ $rc = 0 ]; then
  sync; cat /proc/loadavg
  nice -n 19 $P -B -s "$CODE/parent41.py" "$H/RELEASE.json" "$PIN" prelabel; rc=$?; say "prelabel rc $rc"
fi
touch STOP_GOVERN
say "FINISHED rc $rc"
