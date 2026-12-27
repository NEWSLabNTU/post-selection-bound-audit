#!/usr/bin/env bash
# CL1017-17 seed-08 on 139, r1 (from templates/run_womd_s08_139_TEMPLATE.sh 5aa97505): formal ledger and its read-back,
# certificate part A (ascending, below the ceiling read from B's events on the NAS), then the copy of part B from the
# NAS (digests checked), the merge into production/certificate and its read-back. Run from the 08 runtime folder.
set -eu
umask 077
cd "$(dirname "$0")"
R8=$PWD; S07=$R8/s07
COORD=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_certificate_coord_20261212
test -s "$S07/FULL_INPUTS_VERIFIED.json"
test -s production_s08.py
export PYTHONPATH="$S07/shared/code/derived:$S07/shared/repos/MetaDrive:$S07/shared/repos/ScenarioNet"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261008 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
PY="$S07/runtime/bin/python"
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
m="$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')"
test "$m" -ge 12288
mkdir production
printf 'LEDGER_STAGE_START formal %s\n' "$(date -Iseconds)"
CUDA_VISIBLE_DEVICES="$G" "$PY" -Bu production_s08.py formal "$S07/full_inputs" production
CUDA_VISIBLE_DEVICES= nice -n 10 ionice -c 3 "$PY" -Bu production_s08.py verify_formal "$S07/full_inputs" production
printf 'LEDGER_STAGE_START certificate_part_A %s\n' "$(date -Iseconds)"
CUDA_VISIBLE_DEVICES="$G" "$PY" -Bu production_s08.py certificate_part "$S07/full_inputs" production --role A --coord "$COORD" --stop-file "$R8/STOP_A"
printf 'WAIT_B_COPY %s\n' "$(date -Iseconds)"
for i in $(seq 1 2160); do [ -s "$COORD/B_COPY_VERIFIED.json" ] && break; sleep 60; done
test -s "$COORD/B_COPY_VERIFIED.json"
cat "$COORD/B_COPY_VERIFIED.json"
cp -r "$COORD/part_B" production/certificate_B_copy
(cd production/certificate_B_copy && sha256sum -c --quiet --strict SHA256SUMS.txt)
printf 'B_COPY_LOCAL_VERIFIED %s files %s\n' "$(date -Iseconds)" "$(find production/certificate_B_copy -type f | wc -l)"
CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -Bu production_s08.py merge_certificate "$S07/full_inputs" production --b-copy production/certificate_B_copy
CUDA_VISIBLE_DEVICES= nice -n 10 ionice -c 3 "$PY" -Bu production_s08.py verify_certificate "$S07/full_inputs" production
printf 'LEDGER_DONE %s\n' "$(date -Iseconds)"
