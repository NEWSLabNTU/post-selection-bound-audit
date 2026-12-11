set -u
umask 077
# CL999G supplement 04/05, g4_14: read-only source lines (code_r3): row_i / row_o / apply_threshold / action o.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
R3=/home/thsxw/cl999_ho7b_decision/code_r3
echo "== load_heldout.py row_i/row_o/cand"; grep -n "row_i\|row_o\b\|row_o =\|row_o\[\|cand_off\|candidate" "$R3/load_heldout.py" | cut -c1-220
echo "== load_heldout.py 95-160"; sed -n '95,160p' "$R3/load_heldout.py"
echo "== cl162/core.py apply_threshold"; n=$(grep -n '^def apply_threshold' "$R3/cl162/core.py" | cut -d: -f1); sed -n "${n},$((n+60))p" "$R3/cl162/core.py"
echo "== cl162/core.py row_i/row_o"; grep -n "row_i\|row_o\b\|self.row_o\|class Actions\|Actions(" "$R3/cl162/core.py" | cut -c1-220
echo "== end $(date '+%F %T %z')"
