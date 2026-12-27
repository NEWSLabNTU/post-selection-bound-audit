# Read-only observation on 118 (observe08_r2.py). Writes nothing.
L=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/dense08_handoff_20261212/handoff118_real.log
echo "NOW $(date -Is)"
if tmux has-session -t dense08_handoff118 2>/dev/null; then echo "SESSION dense08_handoff118 UP"; else echo "SESSION dense08_handoff118 DOWN"; fi
grep -E ' (HANDOFF|RECEIPT_CHECK_FAIL|TRACEBACK|EXIT) ' "$L" | cut -c1-600 | sed 's/^/EVENT h118 /'
echo "TAIL $(tail -n 1 "$L" | cut -c1-200)"
echo "$(grep '"epoch"' /home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0/formal_20261008.log | tail -n 1 | cut -c1-90)" | sed 's/^/EPOCH /'
ls -l --time-style=full-iso /home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0/formal_20261008/last.pt | sed 's/^/LAST_PT /'
exit 0
