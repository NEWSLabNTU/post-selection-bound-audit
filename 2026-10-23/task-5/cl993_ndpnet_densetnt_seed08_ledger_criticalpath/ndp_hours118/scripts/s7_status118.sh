nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# S7 status on 118 (read-only): the waiter's log, markers, progress of the run, NDPNet 08 supervisor tail.
J=/home/thsxw/ndp_hours118_20261211
R=/home/thsxw/ndpnet_womd_prep_20261202
echo "NOW $(date -Is)"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo "--- 08 supervisor tail"; tail -2 "$R/formal_08/supervisor.log" | cut -c1-300
echo "--- 08 last update"; tail -c 65536 "$R/formal_08/20261008.log" | grep ADAMW_UPDATED | tail -1 | cut -c1-160
echo "--- job.log tail"; tail -12 "$J/job.log" | cut -c1-300
ps -o pid,etime,args -u thsxw | grep -E "s7_job|n0_ledger" | grep -v grep | cut -c1-200
test -e "$J/NOT_RUN" && echo "MARK_NOT_RUN $(cat "$J/NOT_RUN")"
grep -q "SMOKE_CHECK_EXIT" "$J/job.log" && echo "MARK_SMOKE_DONE"
grep -q "RUN_START" "$J/job.log" && echo "MARK_RUN_START"
test -e "$J/DONE" && echo "MARK_DONE $(cat "$J/DONE")"
test -e "$J/smoke_check.json" && { echo "--- smoke_check"; head -c 1500 "$J/smoke_check.json"; echo; }
test -e "$J/run/timing.jsonl" && echo "RUN_WINDOWS_DONE $(grep -c window_setup "$J/run/timing.jsonl") of 95"
df -B1 /home | tail -1
