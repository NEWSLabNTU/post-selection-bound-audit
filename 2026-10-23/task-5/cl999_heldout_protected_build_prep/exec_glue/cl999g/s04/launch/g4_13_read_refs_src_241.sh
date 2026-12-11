set -u
umask 077
# CL999G supplement 04/05, g4_13: read-only source lines (code_r3) for the sealed G_direct reference fields.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
R3=/home/thsxw/cl999_ho7b_decision/code_r3
echo "== first_round_refs.py 1-175"; sed -n '1,175p' "$R3/first_round_refs.py"
echo "== cl162/core.py 150-180"; sed -n '150,180p' "$R3/cl162/core.py"
echo "== cl162/core.py 280-296"; sed -n '280,296p' "$R3/cl162/core.py"
echo "== cl162/core.py 585-612"; sed -n '585,612p' "$R3/cl162/core.py"
echo "== end $(date '+%F %T %z')"
