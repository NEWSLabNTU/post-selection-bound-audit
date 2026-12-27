# CL1017-16 read-only observation on 133 (tools/observe08.py): key lines of the chain log and the tmux session. Writes nothing.
L=/var/tmp/thsxw_dense08_root_20261211/server_waiter/chain133_real.log
echo "NOW $(date -Is)"
if tmux has-session -t dense08_chain133 2>/dev/null; then echo "SESSION UP"; else echo "SESSION DOWN"; fi
grep -E ' (HANDOFF_CHECK_FAIL|NAS_READ_ERROR|WAIT_FREE|LOCK|LOCK_REMOVED|LAUNCHED|FIRST_PROGRESS|SECOND_READING|RATE_1H_WRITTEN|TRACEBACK|EXIT) ' "$L" | tail -n 12 | cut -c1-600
echo "TAIL $(tail -n 1 "$L" | cut -c1-300)"
