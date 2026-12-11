set -u
# CL999G step 0: read-only listing of bound join-side modules in W/code_r3 (code only, no data)
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
cd /home/thsxw/cl999_ho7b_decision/code_r3 || exit 4
wc -l actions.py prejoin.py prelabel.py displacement.py load_heldout.py
sha256sum actions.py prejoin.py prelabel.py displacement.py load_heldout.py
echo "==FILE actions.py"
cat -n actions.py
echo "==FILE prejoin.py"
cat -n prejoin.py
