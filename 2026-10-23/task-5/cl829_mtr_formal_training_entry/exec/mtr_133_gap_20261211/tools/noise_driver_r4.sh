set -u
# CL1017-14 seed-07 0.1 m noise driver r4, one script for 133 and 139 (r3 noise_driver_133_r3.sh 5101a8b3 ran only in
# the CPU smoke). The two hosts take segments from one plan on the NAS, NAS_ROOT/PLAN.txt (lines "name lo hi", digest
# PLAN_SHA), 139 from the front (asc), 133 from the back (desc). A segment is taken by creating NAS_ROOT/claims/<name>
# (mkdir, atomic; holder.txt inside names the host); a segment held by another host is skipped; one held by this host and
# not yet verified here is resumed. Before taking a segment: no ROOT/HOLD_NEW_SEGMENTS, no ROOT/STOP_NOW, with
# DENSE_CHECK=1 no DenseTNT ledger process seen (supplement CL1017-13; ROOT/DENSE08_SEEN), card free >= 12288 MiB (as
# run_s07.sh), and the space gate tools/space_gate_r2.py (ROOT/RESERVE.json plus this segment's expected bytes). A failed
# check ends the driver before the segment. STOP_NOW also stops a running segment at its next window boundary (reply
# CL1017-15). After a segment process exits 0: ROOT/<name>/SEGMENT_HOST_<time>.json, then a detached tools/nas_copy_r2.sh
# to NAS_ROOT/segments (verify, copy, read back; nothing deleted). A nonzero exit ends the driver (no automatic rerun).
# Environment: NOISE_D, NOISE_HOST, NOISE_ORDER, NAS_ROOT, PLAN_SHA, DENSE_CHECK (0|1), NOISE_ROOT (default noise),
# NOISE_MODE (real; synthetic = CPU stand-in for the mechanics smoke, no card gate).
D=${NOISE_D:?}; HOST=${NOISE_HOST:?}; ORDER=${NOISE_ORDER:-asc}; NASR=${NAS_ROOT:?}; PS=${PLAN_SHA:?}
DC=${DENSE_CHECK:-0}; R=${NOISE_ROOT:-noise}; MODE=${NOISE_MODE:-real}
cd "$D" || exit 3
umask 077
export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
apps() { nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "$1 $p,$m,$o"; done; }
mkdir -p "$R"
[ "$(sha256sum < "$NASR/PLAN.txt" | cut -d' ' -f1)" = "$PS" ] || { echo "NOISE_DRIVER_REFUSED plan digest differs"; exit 3; }
mkdir -p "$NASR/claims" "$NASR/segments"
if [ "$ORDER" = desc ]; then plan=$(tac "$NASR/PLAN.txt"); else plan=$(cat "$NASR/PLAN.txt"); fi
echo "NOISE_DRIVER_START host $HOST mode $MODE order $ORDER root $R nas $NASR plan $PS gpu $G $(date -Iseconds)"
while read -r -u 3 name lo hi; do
  [ -n "$name" ] || continue
  [ -e "$R/$name/SEG_VERIFIED.json" ] && continue
  [ -e "$R/HOLD_NEW_SEGMENTS" ] && { echo "NOISE_DRIVER_HOLD next $name $(date -Iseconds)"; break; }
  [ -e "$R/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE next $name $(date -Iseconds)"; break; }
  if [ "$DC" = 1 ]; then
    dp=$(pgrep -u thsxw -f "${DENSE_PATTERN:-[r]un_ledger_133|[p]redict_ledger_133}" | tr '\n' ' ')
    [ -n "$dp" ] && [ ! -e "$R/DENSE08_SEEN" ] && echo "first seen $(date -Iseconds) pids $dp" > "$R/DENSE08_SEEN"
    [ -e "$R/DENSE08_SEEN" ] && { echo "NOISE_DRIVER_DENSE_SEEN pids ${dp:-none} next $name $(date -Iseconds)"; break; }
  fi
  holder=$(cat "$NASR/claims/$name/holder.txt" 2>/dev/null || true)
  if [ -d "$NASR/claims/$name" ] && [ "${holder%% *}" != "$HOST" ]; then echo "NOISE_SEGMENT_SKIP $name held by ${holder:-unknown}"; continue; fi
  m=na
  if [ "$MODE" = real ]; then
    m=$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')
    [ "$m" -ge 12288 ] || { echo "NOISE_DRIVER_GPU_LOW free_mib $m next $name $(date -Iseconds)"; break; }
  fi
  runtime/bin/python -I -B tools/space_gate_r2.py "$D" "$R" "$lo" "$hi" || { echo "NOISE_DRIVER_SPACE_LOW next $name $(date -Iseconds)"; break; }
  if [ ! -d "$NASR/claims/$name" ]; then
    mkdir "$NASR/claims/$name" 2>/dev/null || { echo "NOISE_SEGMENT_SKIP $name taken just now by another host"; continue; }
    echo "$HOST $(hostname) $(date -Iseconds)" > "$NASR/claims/$name/holder.txt"
    echo "NOISE_SEGMENT_CLAIMED $name"
  else
    echo "NOISE_SEGMENT_RESUME_OWN_CLAIM $name"
  fi
  t0=$(date -Iseconds)
  echo "NOISE_SEGMENT_START $name range $lo $hi free_mib $m $t0"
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
  printf '{"host": "%s", "hostname": "%s", "gpu": "%s", "mode": "%s", "segment": "%s", "range": [%d, %d], "started": "%s", "ended": "%s", "rc": %d}\n' \
    "$HOST" "$(hostname)" "$G" "$MODE" "$name" "$lo" "$hi" "$t0" "$(date -Iseconds)" "$rc" > "$R/$name/SEGMENT_HOST_$(date +%Y%m%dT%H%M%S).json"
  nohup setsid bash tools/nas_copy_r2.sh "$D" "$D/$R/$name" "$NASR/segments" > "$R/$name.nascopy.log" 2>&1 < /dev/null &
  echo "NAS_COPY_SUBMITTED $name pid $!"
  [ -e "$R/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE after $name $(date -Iseconds)"; break; }
done 3<<< "$plan"
echo "NOISE_DRIVER_END $(date -Iseconds)"
