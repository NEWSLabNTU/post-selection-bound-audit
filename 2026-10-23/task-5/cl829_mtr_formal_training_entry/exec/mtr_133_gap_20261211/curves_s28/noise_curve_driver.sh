set -u
# CL1017-28 driver of one curve amplitude of one seed on this host; from noise_driver_r5.sh (c27dca0e). Same plan file,
# allotment, gates (hold, stop, DenseTNT on 133, card free >= 12288 MiB, space gate) and receipts, per segment. The amplitude
# comes from tools/CURVE_AMPS.txt (digest AMPS_SHA, line "name index metres"); the program refuses a pair that is not the
# registered one. After a segment: tools/verify_curve_seg.py, then with NAS_PARENT set tools/nas_copy_r2.sh. Deletes nothing.
# Environment: NOISE_D, NOISE_HOST, CURVE_SEED (06 07 08), CURVE_AMP (line name), NOISE_ALLOT, PLAN_SHA, AMPS_SHA, NAS_PARENT
# (may be empty), DENSE_CHECK, NOISE_MODE (real; synthetic = CPU stand-in), PLAN_FILE, AMPS_FILE, NOISE_TOP (default . ).
D=${NOISE_D:?}; HOST=${NOISE_HOST:?}; SD=${CURVE_SEED:?}; AN=${CURVE_AMP:?}; AL=${NOISE_ALLOT:?}; PS=${PLAN_SHA:?}; AS=${AMPS_SHA:?}
NASP=${NAS_PARENT:-}; DC=${DENSE_CHECK:-0}; MODE=${NOISE_MODE:-real}; PF=${PLAN_FILE:-tools/PLAN_S07_0P1M.txt}; AF=${AMPS_FILE:-tools/CURVE_AMPS.txt}; T=${NOISE_TOP:-.}
cd "$D" || exit 3
umask 077
export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$SD PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
apps() { nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "$1 $p,$m,$o"; done; }
[ "$(sha256sum < "$PF" | cut -d' ' -f1)" = "$PS" ] || { echo "NOISE_DRIVER_REFUSED plan digest differs"; exit 3; }
[ "$(sha256sum < "$AF" | cut -d' ' -f1)" = "$AS" ] || { echo "NOISE_DRIVER_REFUSED amplitude table digest differs"; exit 3; }
set -- $(grep "^$AN " "$AF"); [ "$#" -eq 3 ] || { echo "NOISE_DRIVER_REFUSED $AN not in the amplitude table"; exit 3; }
AI=$2; AM=$3; R=$T/$AN; mkdir -p "$R"; [ -e "$R/RESERVE.json" ] || cp "$T/RESERVE.json" "$R/RESERVE.json"
echo "NOISE_DRIVER_START host $HOST seed $SD amplitude $AM m index $AI mode $MODE allot $AL ($(tr '\n' ' ' < "$AL")) root $R nas ${NASP:-none} plan $PS gpu $G $(date -Iseconds)"
while read -r -u 3 name; do
  [ -n "$name" ] || continue
  set -- $(grep "^$name " "$PF"); [ "$#" -eq 3 ] || { echo "NOISE_DRIVER_REFUSED $name not in the plan"; break; }
  lo=$2; hi=$3
  [ -e "$R/$name/SEG_VERIFIED.json" ] && { echo "NOISE_SEGMENT_ALREADY_VERIFIED $name"; continue; }
  [ -e "$T/HOLD_NEW_SEGMENTS" ] && { echo "NOISE_DRIVER_HOLD next $name $(date -Iseconds)"; break; }
  [ -e "$T/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE next $name $(date -Iseconds)"; break; }
  if [ "$DC" = 1 ]; then
    dp=$(pgrep -u thsxw -f "${DENSE_PATTERN:-[r]un_ledger_133|[p]redict_ledger_133}" | tr '\n' ' ')
    [ -n "$dp" ] && { echo "NOISE_DRIVER_DENSE_SEEN pids $dp next $name $(date -Iseconds)"; break; }
  fi
  m=na
  if [ "$MODE" = real ]; then
    m=$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')
    [ "$m" -ge 12288 ] || { echo "NOISE_DRIVER_GPU_LOW free_mib $m next $name $(date -Iseconds)"; break; }
  fi
  runtime/bin/python -I -B tools/space_gate_r2.py "$D" "$R" "$lo" "$hi" || { echo "NOISE_DRIVER_SPACE_LOW next $name $(date -Iseconds)"; break; }
  t0=$(date -Iseconds)
  echo "NOISE_SEGMENT_START $name range $lo $hi seed $SD amplitude $AM host $HOST free_mib $m $t0"
  apps APPS_BEFORE
  if [ "$MODE" = real ]; then
    CUDA_VISIBLE_DEVICES="$G" runtime/bin/python -Bu tools/noise_curve.py "$D" "$R/$name" "$SD" "$AI" "$AM" "$lo" "$hi" "$T/STOP_NOW"
  else
    CUDA_VISIBLE_DEVICES="" runtime/bin/python -Bu tools/noise_curve.py "$D" "$R/$name" "$SD" "$AI" "$AM" "$lo" "$hi" "$T/STOP_NOW" synthetic
  fi
  rc=$?
  apps APPS_AFTER
  echo "NOISE_SEGMENT_EXIT $name rc $rc $(date -Iseconds)"
  [ "$rc" -eq 0 ] || break
  [ -e "$T/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE after $name $(date -Iseconds)"; break; }
  printf '{"host": "%s", "hostname": "%s", "gpu": "%s", "mode": "%s", "seed": "%s", "amplitude_m": "%s", "segment": "%s", "range": [%d, %d], "started": "%s", "ended": "%s", "rc": %d}\n' \
    "$HOST" "$(hostname)" "$G" "$MODE" "$SD" "$AM" "$name" "$lo" "$hi" "$t0" "$(date -Iseconds)" "$rc" > "$R/$name/SEGMENT_HOST_$(date +%Y%m%dT%H%M%S).json"
  export D R name SD AI AM NASP
  nohup setsid bash -c 'runtime/bin/python -I -B tools/verify_curve_seg.py "$D" "$D/$R/$name" "$SD" "$AI" "$AM" || exit 3
    [ -z "$NASP" ] || bash tools/nas_copy_r2.sh "$D" "$D/$R/$name" "$NASP"' > "$R/$name.finish.log" 2>&1 < /dev/null &
  echo "VERIFY_SUBMITTED $name pid $! nas ${NASP:-none}"
done 3< "$AL"
echo "NOISE_DRIVER_END $(date -Iseconds)"
