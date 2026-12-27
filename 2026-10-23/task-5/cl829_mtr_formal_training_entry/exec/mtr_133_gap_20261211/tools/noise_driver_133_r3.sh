set -u
# CL1017-07 step 2 driver on 133, r3 (r2 4cce06da ran only in the CPU smoke). Added per supplement CL1017-13: no new
# segment once a DenseTNT ledger process (run_ledger_133 / predict_ledger_133, read from the process table only) has been
# seen on 133; the first sighting writes ROOT/DENSE08_SEEN and every later start refuses while it exists.
# r2 header follows. 0.1 m noise for seed 07 in window
# segments, one process per segment, in manifest order from ordinal START to END (default 5858).
# Before each new segment: no ROOT/HOLD_NEW_SEGMENTS (set when step 3 may start), no ROOT/STOP_NOW, card free >= 12288 MiB
# (as run_s07.sh), and, added per supplement CL1017-10, the root space gate tools/space_gate_133.py. A failed check stops
# the driver before that segment, recorded. A running segment is never interrupted by the hold; STOP_NOW stops it at the
# next window boundary. Any nonzero segment exit ends the driver (no automatic rerun). Added per CL1017-10: after each
# segment that exits 0, a detached tools/nas_copy_133.sh verifies the segment and copies it to the NAS; nothing deleted.
# Arguments: START SEG [END]. CPU mechanics smoke only: NOISE_MODE=synthetic (stand-in model, no card), NOISE_ROOT, NAS_PARENT.
D=/var/tmp/thsxw_mtr_womd07_133_20261211
lo=${1:?start ordinal}; SEG=${2:-750}; END=${3:-5858}
MODE=${NOISE_MODE:-real}; R=${NOISE_ROOT:-noise}
NASP=${NAS_PARENT:-/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_133_noise_0p1m_20261211}
cd "$D" || exit 3
umask 077
export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
apps() { nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "$1 $p,$m,$o"; done; }
mkdir -p "$R"
echo "NOISE_DRIVER_START mode $MODE from $lo to $END seg $SEG root $R nas $NASP gpu $G $(date -Iseconds)"
while [ "$lo" -lt "$END" ]; do
  [ -e "$R/HOLD_NEW_SEGMENTS" ] && { echo "NOISE_DRIVER_HOLD next_lo $lo $(date -Iseconds)"; break; }
  [ -e "$R/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE next_lo $lo $(date -Iseconds)"; break; }
  dp=$(pgrep -u thsxw -f "${DENSE_PATTERN:-[r]un_ledger_133|[p]redict_ledger_133}" | tr '\n' ' ')
  [ -n "$dp" ] && [ ! -e "$R/DENSE08_SEEN" ] && echo "first seen $(date -Iseconds) pids $dp" > "$R/DENSE08_SEEN"
  [ -e "$R/DENSE08_SEEN" ] && { echo "NOISE_DRIVER_DENSE_SEEN pids ${dp:-none} next_lo $lo $(date -Iseconds)"; break; }
  hi=$((lo + SEG)); [ "$hi" -gt "$END" ] && hi=$END
  name=$(printf 'seg_%04d_%04d' "$lo" "$hi")
  m=na
  if [ "$MODE" = real ]; then
    m=$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')
    [ "$m" -ge 12288 ] || { echo "NOISE_DRIVER_GPU_LOW free_mib $m next_lo $lo $(date -Iseconds)"; break; }
  fi
  runtime/bin/python -I -B tools/space_gate_133.py "$D" "$R" "$lo" "$hi" || { echo "NOISE_DRIVER_SPACE_LOW next_lo $lo $(date -Iseconds)"; break; }
  echo "NOISE_SEGMENT_START $name free_mib $m $(date -Iseconds)"
  apps APPS_BEFORE
  if [ "$MODE" = real ]; then
    CUDA_VISIBLE_DEVICES="$G" runtime/bin/python -Bu tools/noise_s07_133.py "$D" "$R/$name" "$lo" "$hi" "$R/STOP_NOW"
  else
    CUDA_VISIBLE_DEVICES="" runtime/bin/python -Bu tools/noise_s07_133.py "$D" "$R/$name" "$lo" "$hi" "$R/STOP_NOW" synthetic
  fi
  rc=$?
  apps APPS_AFTER
  echo "NOISE_SEGMENT_EXIT $name rc $rc $(date -Iseconds)"
  [ "$rc" -eq 0 ] || break
  nohup setsid bash tools/nas_copy_133.sh "$D/$R/$name" "$NASP" > "$R/$name.nascopy.log" 2>&1 < /dev/null &
  echo "NAS_COPY_SUBMITTED $name pid $!"
  [ -e "$R/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE after $name $(date -Iseconds)"; break; }
  lo=$hi
done
echo "NOISE_DRIVER_END next_lo $lo $(date -Iseconds)"
