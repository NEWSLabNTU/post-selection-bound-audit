set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
C=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final
T="$R/one_center_checkpoint"
export PYTHONPATH="$R/deps" PYTHONDONTWRITEBYTECODE=1 XDG_CACHE_HOME="$R/cache" TORCH_HOME="$R/cache/torch" MPLCONFIGDIR="$R/cache/mpl"
PY=/home/thsxw/cl820/cl823/venv/bin/python
"$PY" -u "$R/two_seed_launcher/train_seed.py" verify "$T/20261006"
head -n 1 "$C/order_20261007.jsonl" >"$T/order/order_20261007.jsonl"
bash "$R/two_seed_launcher/run_serial.sh" "$T" "$T/order" 20261007
grep 'ADAMW_UPDATED\|"event": "fit_end"' "$T/20261007.log" | tail -n 2
