# Read-only observation on 133 (observe08_r2.py). Writes nothing.
N=/var/tmp/thsxw_dense08_root_20261211
echo "NOW $(date -Is)"
for s in dense08_chain133 dense08_follow133; do if tmux has-session -t $s 2>/dev/null; then echo "SESSION $s UP"; else echo "SESSION $s DOWN"; fi; done
grep -E ' (HANDOFF_CHECK_FAIL|NAS_READ_ERROR|LOCK|LOCK_REMOVED|LAUNCHED|FIRST_PROGRESS|RATE_1H_WRITTEN|TRACEBACK|EXIT) ' "$N/server_waiter/chain133_real.log" | cut -c1-600 | sed 's/^/EVENT chain /'
grep -E ' (LAUNCH_SEEN|READING|READ_FAILED|READBACK|LEDGER_EXIT|TRACEBACK|EXIT) ' "$N/follow_tmux_20261213/follow133_real.log" | cut -c1-600 | sed 's/^/EVENT follow /'
echo "TAIL chain $(tail -n 1 "$N/server_waiter/chain133_real.log" | cut -c1-200)"
echo "TAIL follow $(tail -n 1 "$N/follow_tmux_20261213/follow133_real.log" | cut -c1-300)"
exit 0
