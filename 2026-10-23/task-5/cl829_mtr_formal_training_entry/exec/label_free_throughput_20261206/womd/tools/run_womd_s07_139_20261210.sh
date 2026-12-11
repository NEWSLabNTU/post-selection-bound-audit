#!/usr/bin/env bash
set -eu
umask 077
cd /var/tmp/thsxw_mtr_womd07_139_20261210
test -s FULL_INPUTS_VERIFIED.json
export PYTHONPATH="$PWD/shared/code/derived:$PWD/shared/repos/MetaDrive:$PWD/shared/repos/ScenarioNet"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
m="$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')"
test "$m" -ge 12288
mkdir production
for step in formal certificate; do
  printf 'LEDGER_STAGE_START %s %s\n' "$step" "$(date -Iseconds)"
  CUDA_VISIBLE_DEVICES="$G" runtime/bin/python -Bu production_s07.py "$step" full_inputs production
  CUDA_VISIBLE_DEVICES= nice -n 10 ionice -c 3 runtime/bin/python -Bu production_s07.py "verify_$step" full_inputs production
done
printf 'LEDGER_DONE %s\n' "$(date -Iseconds)"

