# CL1017-16 read-only observation on 118 (tools/observe08.py): key lines of the handoff log and the tmux session. Writes nothing.
L=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/dense08_handoff_20261212/handoff118_real.log
echo "NOW $(date -Is)"
if tmux has-session -t dense08_handoff118 2>/dev/null; then echo "SESSION UP"; else echo "SESSION DOWN"; fi
grep -E ' (HANDOFF|RECEIPT_CHECK_FAIL|TRACEBACK|EXIT) ' "$L" | cut -c1-600
echo "TAIL $(tail -n 1 "$L" | cut -c1-300)"
