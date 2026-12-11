set -u
umask 077
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
# CL999G supplement 04 (c4ef3f2b), g4_02: read-only source reads in W/code_r3. No data, no label, no private root.
W=/home/thsxw/cl999_ho7b_decision/code_r3
echo "== FILE cl240_core.py"; cat "$W/cl240_core.py"
echo "== cl253_core.py defs"; grep -n "^def \|^[A-Z_]* = \|^import\|^from" "$W/cl253_core.py"
echo "== cl253_core.py placebo / nat parts"; grep -n -i "placebo\|donor\|H_nat\|native mode\|def nat" "$W/cl253_core.py"
echo "== handoff.py"; grep -n "^def \|^class \|^[A-Z_]* = \|n6_1se\|grid\|'m'\|\.m\b" "$W/handoff.py" | head -80
echo "== ledger.py defs"; grep -n "^def \|^[A-Z_]* = " "$W/cl131/ledger.py"
echo "== load_heldout.py defs"; grep -n "^def \|^class \|    def \|self\.[a-z_0-9]* = " "$W/load_heldout.py" | head -120
