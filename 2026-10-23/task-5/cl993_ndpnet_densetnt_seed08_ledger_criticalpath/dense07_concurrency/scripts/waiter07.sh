#!/bin/bash
# Serial branch, step 2: detached waiter on 133, no time limit. When the 06 supervisor has written finished_at.txt,
# launch the 07 ledger with the same launcher (launch07.sh beside this file) if and only if 06 wrote exit code 0
# and its receipt.json; otherwise record why and do not launch. Polls once a minute; writes only in its own folder.
set -u
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
R06=$W/runtime/full_densetnt_20261006
D=$(cd "$(dirname "$0")" && pwd)
echo "waiter start $(date -Is) pid $$" >> "$D/waiter.log"
while [ ! -e "$R06/finished_at.txt" ]; do sleep 60; done
rc=$(cat "$R06/exit_code.txt" 2>/dev/null || echo missing)
if [ -e "$W/ledger_densetnt_20261006/receipt.json" ]; then receipt=present; else receipt=absent; fi
echo "06 finished_at $(cat "$R06/finished_at.txt") exit_code=$rc receipt=$receipt seen $(date -Is)" >> "$D/waiter.log"
if [ "$rc" = "0" ] && [ "$receipt" = present ]; then
  bash "$D/launch07.sh" > "$D/launch07.txt" 2>&1
  echo "launcher exit $? at $(date -Is)" >> "$D/waiter.log"
else
  echo "NOT LAUNCHED at $(date -Is): 06 exit_code=$rc receipt=$receipt" >> "$D/waiter.log"
fi
