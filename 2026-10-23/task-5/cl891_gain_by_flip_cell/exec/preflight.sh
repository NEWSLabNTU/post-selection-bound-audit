nvidia-smi
free -g
date -Iseconds
set -eu
base=/home/thsxw/cl131
feat="$base/policy_pipeline_v1_0/features"
for seed in 20261006 20261007 20261008; do
  ledger="$base/formal_s$seed/ledger"
  sha256sum "$ledger/HEADER.json" "$ledger/LEDGER.jsonl" "$base/cl247_bias/real/out/PER_WINDOW_s$seed.csv"
done
sha256sum "$feat/eval_windows.csv" "$feat/windows_index.csv" "$feat/index_oi.npy" "$base/cl247_bias/real/out/SUMMARY.json"
ls -ld "$base/cl887_flip_overlap"
printf 'cl891_exists='; if test -e "$base/cl887_flip_overlap/cl891"; then printf 'yes\n'; else printf 'no\n'; fi
/usr/bin/python3 -B -c 'import numpy; print(numpy.__version__)'
