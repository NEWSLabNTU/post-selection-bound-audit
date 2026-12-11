W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
export TMPDIR="$W/runtime" XDG_CACHE_HOME="$W/runtime" MPLCONFIGDIR="$W/runtime" TORCH_HOME="$W/runtime" CUDA_CACHE_PATH="$W/runtime" PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$W/entry"
"$W/venv/bin/python" -B import_branch.py densetnt
printf 'DENSE_EXIT=%s\n' "$?"
"$W/venv/bin/python" -B import_branch.py ndpnet
printf 'NDP_EXIT=%s\n' "$?"
"$W/venv/bin/python" -B predict_ledger_133.py --help
bash -n run_ledger_133.sh
df -B1 "$W"
