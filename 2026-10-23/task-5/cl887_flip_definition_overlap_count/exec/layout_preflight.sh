set -eu
base=/home/thsxw/cl131
code="$base/policy_pipeline_v1_2_cl224/supp01/code"
sed -n '65,147p' "$code/cl162/core.py"
feat="$base/policy_pipeline_v1_0/features"
ls -1 "$feat"
for seed in 20261006 20261007 20261008; do
  ledger="$base/formal_s$seed/ledger"
  sha256sum "$ledger/LEDGER.jsonl"
  wc -l "$ledger/LEDGER.jsonl"
  head -n 1 "$ledger/LEDGER.jsonl"
done
sha256sum "$feat/eval_windows.csv" "$feat/windows_index.csv" "$feat/index_oi.npy"
command -v nohup
ls -l /usr/bin/time
