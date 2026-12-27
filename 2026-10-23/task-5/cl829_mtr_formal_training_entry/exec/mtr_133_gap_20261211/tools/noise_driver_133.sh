set -u
# CL1017-07 step 2 driver on 133: 0.1 m noise for seed 07 in window segments, one process per segment, in manifest
# order from ordinal $1. Before each new segment: no noise/HOLD_NEW_SEGMENTS (set when step 3 may start), no
# noise/STOP_NOW, card free >= 12288 MiB (as run_s07.sh). A running segment is never interrupted by the hold; STOP_NOW
# stops it at the next window boundary. Any nonzero segment exit ends the driver (no automatic rerun).
D=/var/tmp/thsxw_mtr_womd07_133_20261211
SEG=${2:-750}
cd "$D" || exit 3
umask 077
export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
apps() { nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "$1 $p,$m,$o"; done; }
mkdir -p noise
lo=${1:?start ordinal}
echo "NOISE_DRIVER_START from $lo seg $SEG gpu $G $(date -Iseconds)"
while [ "$lo" -lt 5858 ]; do
  [ -e noise/HOLD_NEW_SEGMENTS ] && { echo "NOISE_DRIVER_HOLD next_lo $lo $(date -Iseconds)"; break; }
  [ -e noise/STOP_NOW ] && { echo "NOISE_DRIVER_STOP_FILE next_lo $lo $(date -Iseconds)"; break; }
  hi=$((lo + SEG)); [ "$hi" -gt 5858 ] && hi=5858
  m=$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')
  [ "$m" -ge 12288 ] || { echo "NOISE_DRIVER_GPU_LOW free_mib $m next_lo $lo $(date -Iseconds)"; break; }
  name=$(printf 'seg_%04d_%04d' "$lo" "$hi")
  echo "NOISE_SEGMENT_START $name free_mib $m $(date -Iseconds)"
  apps APPS_BEFORE
  CUDA_VISIBLE_DEVICES="$G" runtime/bin/python -Bu tools/noise_s07_133.py "$D" "noise/$name" "$lo" "$hi" noise/STOP_NOW
  rc=$?
  apps APPS_AFTER
  echo "NOISE_SEGMENT_EXIT $name rc $rc $(date -Iseconds)"
  [ "$rc" -eq 0 ] || break
  [ -e noise/STOP_NOW ] && { echo "NOISE_DRIVER_STOP_FILE after $name $(date -Iseconds)"; break; }
  lo=$hi
done
echo "NOISE_DRIVER_END next_lo $lo $(date -Iseconds)"
