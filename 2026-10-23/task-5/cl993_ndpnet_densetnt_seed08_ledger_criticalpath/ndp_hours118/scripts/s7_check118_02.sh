nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# S7 pre-check 02 on 118 (12-11): where does the NDPNet training get torch_geometric from? Read-only: writes nothing,
# sends no signal; reads the launcher, the identity log and the PYTHONPATH of this line's own training process.
R=/home/thsxw/ndpnet_womd_prep_20261202
echo "=== $R"; ls -la --time-style=+%m-%d_%H:%M "$R"
echo "=== two_seed_launcher"; ls -la --time-style=+%m-%d_%H:%M "$R/two_seed_launcher" | head -30
echo "=== train_seed.py path lines"; grep -nE "sys\.path|PYTHONPATH|torch_geometric|deps|site-packages|import " "$R/two_seed_launcher/train_seed.py" | head -40 | cut -c1-220
echo "=== identity.log head (formal_08)"; head -c 1700 "$R/formal_08/identity.log" | cut -c1-300; echo
echo "=== PYTHONPATH and PATH of the 08 training process 3603293"
tr '\0' '\n' < /proc/3603293/environ 2>&1 | grep -E '^(PYTHONPATH|PATH|VIRTUAL_ENV|PYTHONHOME|OMP_NUM_THREADS)=' | cut -c1-400
echo "=== dirs named torch_geometric / torch_cluster / torch_scatter / deps (depth 5)"
find "$R" /home/thsxw/cl820 /mnt/renegade/thsxw/ndpnet_womd_prep_20261202 -maxdepth 5 -type d \( -name torch_geometric -o -name torch_cluster -o -name torch_scatter -o -name deps -o -name 'torch_geometric-*' \) 2>/dev/null | head -20
echo "=== pth files in the venvs"; ls /home/thsxw/cl820/cl823/venv/lib/python3.10/site-packages/*.pth /home/thsxw/cl820/venv/lib/python3.10/site-packages/*.pth 2>&1 | head
for f in /home/thsxw/cl820/cl823/venv/lib/python3.10/site-packages/*.pth; do echo "--- $f"; head -5 "$f"; done
echo "=== end $(date --iso-8601=seconds)"
