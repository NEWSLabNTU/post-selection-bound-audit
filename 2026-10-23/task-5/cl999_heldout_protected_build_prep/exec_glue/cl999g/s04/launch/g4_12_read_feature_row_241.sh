set -u
umask 077
# CL999G supplement 04/05, g4_12: read-only. How code_r3 defines feature_row / slot / candidate_index of the sealed
# references (G_direct), and the failing case's trace (stand-in run A, exit 2 before any label read).
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
R3=/home/thsxw/cl999_ho7b_decision/code_r3
J=/home/thsxw/cl999_glue_rehearsal/join_build
echo "== A failure trace"; grep -o '"trace":"[^"]*"' "$J/g4_02/priv/A/failure.json" | sed 's/\n/\n/g'
echo "== feature_row / candidate_index / row_off occurrences"
grep -n "feature_row\|candidate_index\|row_off\|'slot'\|\"slot\"" "$R3"/*.py "$R3"/cl131/*.py "$R3"/cl162/*.py | cut -c1-240
echo "== end $(date '+%F %T %z')"
