#!/usr/bin/env bash
# CL1017-17 seed-08 on 133, r3 (supersedes run_s08_133_B_r2.sh 07940e43, never run or sent): adds the supplement
# CL1017-10 root-space check before part B (space_check_b_r1.sh: free >= 29,016,860,839 + 55,027,705,840 B, else exit 5).
# r2 superseded s08_r1/run_s08_133_B_r1.sh 74c7fcb8: certificate part B
# (descending from window 5857; floor after its first hour, re-balanced hourly, only rising; supplement CL1017-13 co-run
# rule with DenseTNT; stop file STOP_B), then the part folder to the NAS with SHA256SUMS.txt, read back, and
# B_COPY_VERIFIED.json in the coordination folder for 139. A's expected start = the time the trigger saw the terminal
# checkpoint (TERMINAL_SEEN.json) + 6300 s. Waits up to 6 h for 12288 MiB free on GPU0. Deletes nothing.
set -eu
umask 077
cd "$(dirname "$0")"
R8=$PWD; S07=$(readlink -f "$R8/s07")
COORD=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_certificate_coord_20261212
ls "$S07"/FULL_INPUTS_VERIFIED*.json > /dev/null
test -s production_s08.py
seen=$(sed -n 's/.*"seen_epoch": \([0-9]*\).*/\1/p' TERMINAL_SEEN.json)
test -n "$seen"
A_START=$((seen + 6300))
bash space_check_b_r1.sh "$R8" 84044566679
export PYTHONPATH="$S07/shared/code/derived:$S07/shared/repos/MetaDrive:$S07/shared/repos/ScenarioNet"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261008 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
PY="$S07/runtime/bin/python"
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
for k in $(seq 1 72); do
  m="$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')"
  [ "$m" -ge 12288 ] && break
  printf 'GPU_WAIT free_mib %s %s\n' "$m" "$(date -Iseconds)"; sleep 300
done
test "$m" -ge 12288
printf 'GPU_FREE_MIB %s %s\n' "$m" "$(date -Iseconds)"; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
mkdir -p production "$COORD"
printf 'LEDGER_STAGE_START certificate_part_B %s a_start %s\n' "$(date -Iseconds)" "$A_START"
CUDA_VISIBLE_DEVICES="$G" "$PY" -Bu production_s08.py certificate_part "$S07/full_inputs" production --role B --coord "$COORD" --stop-file "$R8/STOP_B" --a-start-epoch "$A_START"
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
