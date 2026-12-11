set -eu
base=/home/thsxw/cl131
code="$base/policy_pipeline_v1_2_cl224/supp01/code"
reader="$code/inputs/cl131/ledger.py"
wc -l "$reader"
sed -n '1,75p' "$reader"
grep -nE '^def (_ledger_rows|load_shard)|^from |^import ' "$reader"
sed -n '/^def _ledger_rows/,/^def /p; /^def load_shard/,/^def /p' "$reader"
grep -nE 'row_off|n_rows|window_id|x_oi|^class Dev|^from |^import ' "$code/cl162/core.py" | head -100
command -v python3
CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 -c 'import numpy; print(numpy.__version__)'
