#!/usr/bin/env bash
# CL1017-17 seed-08 on 133, r1: certificate part B (descending from window 5857, floor after its first hour, supplement
# CL1017-13 co-run rule with DenseTNT, stop file STOP_B), then the part folder to the NAS with SHA256SUMS.txt, read back,
# and B_COPY_VERIFIED.json in the coordination folder for 139. Run from the 08 runtime folder. Deletes nothing.
set -eu
umask 077
cd "$(dirname "$0")"
R8=$PWD; S07=$R8/s07
COORD=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_certificate_coord_20261212
test -s "$S07/FULL_INPUTS_VERIFIED_133.json"
test -s production_s08.py
export PYTHONPATH="$S07/shared/code/derived:$S07/shared/repos/MetaDrive:$S07/shared/repos/ScenarioNet"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261008 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
PY="$S07/runtime/bin/python"
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
m="$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')"
test "$m" -ge 12288
mkdir -p production "$COORD"
printf 'LEDGER_STAGE_START certificate_part_B %s\n' "$(date -Iseconds)"
CUDA_VISIBLE_DEVICES="$G" "$PY" -Bu production_s08.py certificate_part "$S07/full_inputs" production --role B --coord "$COORD" --stop-file "$R8/STOP_B"
P=production/certificate_B
(cd "$P" && find . -type f ! -name SHA256SUMS.txt -printf '%P\n' | LC_ALL=C sort | xargs -d '\n' sha256sum > SHA256SUMS.txt)
test ! -e "$COORD/part_B" && test ! -e "$COORD/part_B.copying"
cp -r "$P" "$COORD/part_B.copying"
(cd "$COORD/part_B.copying" && sha256sum -c --quiet --strict SHA256SUMS.txt)
n_local=$(find "$P" -type f | wc -l); n_nas=$(find "$COORD/part_B.copying" -type f | wc -l)
test "$n_local" = "$n_nas"
mv "$COORD/part_B.copying" "$COORD/part_B"
printf '{"files": %d, "bytes": %d, "sha256sums_sha256": "%s", "time": "%s", "host": "%s"}\n' "$n_nas" \
  "$(du -sb "$COORD/part_B" | cut -f1)" "$(sha256sum < "$P/SHA256SUMS.txt" | cut -d' ' -f1)" "$(date -Iseconds)" "$(hostname)" > "$COORD/B_COPY_VERIFIED.json.tmp"
mv "$COORD/B_COPY_VERIFIED.json.tmp" "$COORD/B_COPY_VERIFIED.json"
printf 'B_DONE_AND_COPIED %s\n' "$(date -Iseconds)"
