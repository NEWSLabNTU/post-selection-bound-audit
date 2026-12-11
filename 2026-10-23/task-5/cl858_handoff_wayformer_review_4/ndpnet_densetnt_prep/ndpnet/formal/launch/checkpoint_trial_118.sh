set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
C=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final
OUT="$R/one_center_checkpoint"
mkdir "$OUT"
mkdir "$OUT/order"
head -n 1 "$C/order_20261006.jsonl" >"$OUT/order/order_20261006.jsonl"
bash "$R/two_seed_launcher/run_serial.sh" "$OUT" "$OUT/order" 20261006
tail -n 3 "$OUT/20261006.log"
grep 'ADAMW_UPDATED' "$OUT/20261006.log"
