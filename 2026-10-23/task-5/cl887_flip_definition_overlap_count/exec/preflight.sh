nvidia-smi
free -g
date -Iseconds
set -eu
base=/home/thsxw/cl131
for seed in 20261006 20261007 20261008; do
  ledger="$base/formal_s$seed/ledger"
  test -d "$ledger"
  sha256sum "$ledger/HEADER.json" "$base/cl247_bias/real/out/PER_WINDOW_s$seed.csv"
  ls -1 "$ledger" | head -n 12
done
code="$base/policy_pipeline_v1_2_cl224/supp01/code"
ls -ld "$code" "$base/policy_pipeline_v1_0/features" "$base/formal_s20261007/cache_v2"
sha256sum "$code/cl162/core.py" "$code/cl162/features_v1.py" "$code/cl162/labels.py" "$code/cl162/report.py" "$code/inputs/stat_inference.py"
find "$code" -maxdepth 4 -type f -name 'ledger.py' -print -exec sha256sum {} \;
printf 'output_exists='; if test -e "$base/cl887_flip_overlap"; then printf 'yes\n'; else printf 'no\n'; fi
