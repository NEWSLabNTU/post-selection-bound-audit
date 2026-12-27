#!/usr/bin/env bash
# Seed-08 on 139: the part of run_s08_139_r2.sh (b7dcb0ff) from the second gpu_wait on, line for line, for the case that
# certificate part A was stopped by STOP_A (space gate) and the run script therefore ended. Part A resumes after its last
# finished window (PART_PROGRESS.jsonl, shard digests checked). The formal ledger must be read back already. Started by
# space_gate_a_139_r1.sh, once. Deletes nothing; no other account's process is touched.
set -eu
umask 077
cd "$(dirname "$0")/.."
R8=$PWD; S07=$(readlink -f "$R8/s07")
COORD=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_certificate_coord_20261212
test -s "$S07/FULL_INPUTS_VERIFIED.json"
test -s production_s08.py
test -s production/formal/READBACK.json
test ! -e "$R8/STOP_A"
export PYTHONPATH="$S07/shared/code/derived:$S07/shared/repos/MetaDrive:$S07/shared/repos/ScenarioNet"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261008 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
PY="$S07/runtime/bin/python"
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
gpu_wait() {
  for k in $(seq 1 72); do
    m="$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')"
    [ "$m" -ge 12288 ] && { printf 'GPU_FREE_MIB %s %s\n' "$m" "$(date -Iseconds)"; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; return 0; }
    printf 'GPU_WAIT free_mib %s %s\n' "$m" "$(date -Iseconds)"; sleep 300
  done
  printf 'GPU_WAIT_GAVE_UP %s\n' "$(date -Iseconds)"; return 1
}
gpu_wait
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
