set -u
umask 077
# CL999G supplement 04/05, g4_20: read-only. code_r3 handoff.load body and its callers (return shape).
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
R3=/home/thsxw/cl999_ho7b_decision/code_r3
echo "== handoff.py 60-130"; sed -n '60,130p' "$R3/handoff.py"
echo "== callers"; grep -n "handoff\.load\|HO\.load\| load(data\|from handoff import" "$R3"/*.py | cut -c1-220
echo "== end $(date '+%F %T %z')"
