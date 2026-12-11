set -u
umask 077
# CL999G supplement 04/05, g4_15: read-only source lines: load_heldout ledger-vs-feature-row check; ledger o encoding.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
R3=/home/thsxw/cl999_ho7b_decision/code_r3
echo "== load_heldout.py 225-290"; sed -n '225,290p' "$R3/load_heldout.py"
echo "== ledger.py o/i/a_type writes"; grep -n "'o'\|\"o\"\|a_o\|A_DEL\|A_REP\|slot" "$R3/cl131/ledger.py" | cut -c1-200 | head -40
echo "== semantics.py o/slot"; grep -n "slot\|'o'" "$R3/cl131/semantics.py" | cut -c1-200 | head -30
echo "== end $(date '+%F %T %z')"
