#!/bin/bash
# The label-free pass on the twelve real ledgers, started when the last ledger is accepted. Runs in tmux on 241, needs nobody. Slowed by govern241.py while S5 works.
# Usage: chain241.sh <folder made by make_free41.py> <sha256 of its RELEASE.json> <code folder>
H=$1; PIN=$2; CODE=$3
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
T=/home/thsxw/cl1341_mtr_ledgers_from139_20261223/admin
cd "$H" || exit 9
umask 077
say() { echo "$(date '+%F %T') $*"; }
say "waits for the eight ledgers"
until [ "$(ls $T/ACCEPTED_0*.json 2>/dev/null | wc -l)" = 8 ]; do
  if grep -q " EXIT " /home/thsxw/cl1341_transfer_code/receive_r4.log; then sleep 30; [ "$(ls $T/ACCEPTED_0*.json 2>/dev/null | wc -l)" = 8 ] && break; say "the receiver has ended without the eighth"; exit 8; fi
  sleep 30
done
say "eight accepted; free on /home $(df --output=avail -BG /home | tail -1)"
echo 1 > PACE
nice -n 19 $P -u -IB govern241.py "$H/PACE" 3 3 110 40 2099191 2099192 2099193 > govern.log 2>&1 &
export FIRST_READ_PACE="$H/PACE"
nice -n 19 $P -B -s "$CODE/parent41.py" "$H/RELEASE.json" "$PIN" check; rc=$?; say "check rc $rc"
if [ $rc = 0 ]; then
  sync; cat /proc/loadavg
  nice -n 19 $P -B -s "$CODE/parent41.py" "$H/RELEASE.json" "$PIN" prelabel; rc=$?; say "prelabel rc $rc"
fi
touch STOP_GOVERN
say "FINISHED rc $rc"
