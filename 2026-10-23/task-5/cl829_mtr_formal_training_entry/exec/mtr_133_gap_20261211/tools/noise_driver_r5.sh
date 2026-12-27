set -u
# CL1017-14 seed-07 0.1 m noise driver r5, one script for 133 and 139 (r4 f00ba7df never ran: it took segments through
# claim directories on the NAS, which 139 mounts read-only). One plan, tools/PLAN_S07_0P1M.txt (lines "name lo hi",
# digest PLAN_SHA), is shared by both hosts; the executor keeps one allotment table on the PC and gives each host a
# disjoint list of segment names (NOISE_ALLOT, run in the listed order), so no segment is run on both. Before each
# segment: no ROOT/HOLD_NEW_SEGMENTS, no ROOT/STOP_NOW, with DENSE_CHECK=1 no DenseTNT ledger process seen (supplement
# CL1017-13; ROOT/DENSE08_SEEN), card free >= 12288 MiB (as run_s07.sh), and the space gate tools/space_gate_r2.py
# (ROOT/RESERVE.json plus this segment's expected bytes); a failed check ends the driver before the segment. STOP_NOW also
# stops a running segment at its next window boundary (reply CL1017-15). After a segment process exits 0:
# ROOT/<name>/SEGMENT_HOST_<time>.json, then detached: with NAS_PARENT set, tools/nas_copy_r2.sh (verify, copy, read
# back); without it, tools/verify_seg_133.py only (the segment stays local until relayed). Nothing is deleted. A nonzero
# exit ends the driver. Environment: NOISE_D, NOISE_HOST, NOISE_ALLOT, PLAN_SHA, NAS_PARENT (may be empty), DENSE_CHECK,
# NOISE_ROOT (default noise), NOISE_MODE (real; synthetic = CPU stand-in for the mechanics smoke, no card gate), PLAN_FILE
# (default tools/PLAN_S07_0P1M.txt).
D=${NOISE_D:?}; HOST=${NOISE_HOST:?}; AL=${NOISE_ALLOT:?}; PS=${PLAN_SHA:?}; NASP=${NAS_PARENT:-}
DC=${DENSE_CHECK:-0}; R=${NOISE_ROOT:-noise}; MODE=${NOISE_MODE:-real}; PF=${PLAN_FILE:-tools/PLAN_S07_0P1M.txt}
cd "$D" || exit 3
umask 077
export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
apps() { nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "$1 $p,$m,$o"; done; }
mkdir -p "$R"
[ "$(sha256sum < "$PF" | cut -d' ' -f1)" = "$PS" ] || { echo "NOISE_DRIVER_REFUSED plan digest differs"; exit 3; }
echo "NOISE_DRIVER_START host $HOST mode $MODE allot $AL ($(tr '\n' ' ' < "$AL")) root $R nas ${NASP:-none} plan $PS gpu $G $(date -Iseconds)"
while read -r -u 3 name; do
  [ -n "$name" ] || continue
  set -- $(grep "^$name " "$PF"); [ "$#" -eq 3 ] || { echo "NOISE_DRIVER_REFUSED $name not in the plan"; break; }
  lo=$2; hi=$3
  [ -e "$R/$name/SEG_VERIFIED.json" ] && { echo "NOISE_SEGMENT_ALREADY_VERIFIED $name"; continue; }
  [ -e "$R/HOLD_NEW_SEGMENTS" ] && { echo "NOISE_DRIVER_HOLD next $name $(date -Iseconds)"; break; }
  [ -e "$R/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE next $name $(date -Iseconds)"; break; }
  if [ "$DC" = 1 ]; then
    dp=$(pgrep -u thsxw -f "${DENSE_PATTERN:-[r]un_ledger_133|[p]redict_ledger_133}" | tr '\n' ' ')
    [ -n "$dp" ] && [ ! -e "$R/DENSE08_SEEN" ] && echo "first seen $(date -Iseconds) pids $dp" > "$R/DENSE08_SEEN"
    [ -e "$R/DENSE08_SEEN" ] && { echo "NOISE_DRIVER_DENSE_SEEN pids ${dp:-none} next $name $(date -Iseconds)"; break; }
  fi
  m=na
  if [ "$MODE" = real ]; then
    m=$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')
    [ "$m" -ge 12288 ] || { echo "NOISE_DRIVER_GPU_LOW free_mib $m next $name $(date -Iseconds)"; break; }
  fi
  runtime/bin/python -I -B tools/space_gate_r2.py "$D" "$R" "$lo" "$hi" || { echo "NOISE_DRIVER_SPACE_LOW next $name $(date -Iseconds)"; break; }
  t0=$(date -Iseconds)
  echo "NOISE_SEGMENT_START $name range $lo $hi host $HOST free_mib $m $t0"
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
  if [ -n "$NASP" ]; then
    nohup setsid bash tools/nas_copy_r2.sh "$D" "$D/$R/$name" "$NASP" > "$R/$name.nascopy.log" 2>&1 < /dev/null &
    echo "NAS_COPY_SUBMITTED $name pid $!"
  else
    nohup setsid runtime/bin/python -I -B tools/verify_seg_133.py "$D" "$D/$R/$name" > "$R/$name.verify.log" 2>&1 < /dev/null &
    echo "VERIFY_SUBMITTED $name pid $!"
  fi
  [ -e "$R/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE after $name $(date -Iseconds)"; break; }
done 3< "$AL"
echo "NOISE_DRIVER_END $(date -Iseconds)"
