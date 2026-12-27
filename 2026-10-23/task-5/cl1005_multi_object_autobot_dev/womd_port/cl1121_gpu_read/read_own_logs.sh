date -Iseconds
B=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
ls -la --time-style=+%m-%dT%H:%M:%S $B | cut -c1-160
echo "== later steps folder"; ls -la --time-style=+%m-%dT%H:%M:%S $B/waiter_s07_later
echo "== waiter config"; head -c 5000 $B/waiter_s07_later.json
echo; echo "== step params (names only)"; for f in $B/waiter_s07_later/params_*.json; do echo "-- $f"; head -c 1500 $f; echo; done
echo "== logs"; for f in $(find $B/waiter_s07_later $B/s07_rearm_chain_package -maxdepth 1 -type f \( -name '*.log' -o -name '*.jsonl' -o -name '*.txt' \)); do echo "-- $f"; tail -n 4 $f | cut -c1-700; done
echo "== rearm step"; head -c 4000 $B/s07_rearm_chain_package/STEP.json
echo "=== end"
