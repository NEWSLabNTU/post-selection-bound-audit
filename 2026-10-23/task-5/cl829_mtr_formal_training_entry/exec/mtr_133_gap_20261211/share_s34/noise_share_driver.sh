set -u
# CL1020-34 driver of ONE claimed segment on 133 with the output on the NAS. From noise_curve_driver.sh / noise_reg_driver.sh: same
# plan file, set tables, gates (hold, stop, DenseTNT, card free >= 12288 MiB) and receipts; noise_share.py computes; the space gate
# asks the NAS (NAS_FLOOR bytes free). The segment is written in OUT/writing_133/<seg>; after the segment check of its set passed it
# is renamed to OUT/<seg>, the name the pull from 139 uses. Deletes nothing.
# Environment: NOISE_D, NOISE_HOST, CURVE_SEED, CURVE_AMP (line of the set table), SHARE_SEG, SHARE_OUT (NAS folder of the set),
# SHARE_LEDGERS (local folder of this segment), PLAN_SHA, CURVE_SHA, SETS_SHA, NOISE_MODE, DENSE_CHECK, PLAN_FILE, NOISE_TOP
D=${NOISE_D:?}; HOST=${NOISE_HOST:?}; SD=${CURVE_SEED:?}; AN=${CURVE_AMP:?}; name=${SHARE_SEG:?}; OUT=${SHARE_OUT:?}; LED=${SHARE_LEDGERS:?}
DC=${DENSE_CHECK:-1}; MODE=${NOISE_MODE:-real}; PF=${PLAN_FILE:-tools/PLAN_S07_0P1M.txt}; T=${NOISE_TOP:-.}
cd "$D" || exit 3
umask 077
export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$SD PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
apps() { nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "$1 $p,$m,$o"; done; }
case "$AN" in amp*) AF=tools/CURVE_AMPS.txt; AS=${CURVE_SHA:?}; V=tools/verify_curve_seg.py ;; *) AF=tools/REG_SETS.txt; AS=${SETS_SHA:?}; V=tools/verify_reg_seg.py ;; esac
[ "$(sha256sum < "$PF" | cut -d' ' -f1)" = "${PLAN_SHA:?}" ] || { echo "NOISE_DRIVER_REFUSED plan digest differs"; exit 3; }
[ "$(sha256sum < "$AF" | cut -d' ' -f1)" = "$AS" ] || { echo "NOISE_DRIVER_REFUSED set table digest differs"; exit 3; }
set -- $(grep "^$AN " "$AF"); [ "$#" -eq 3 ] || { echo "NOISE_DRIVER_REFUSED $AN not in the set table"; exit 3; }; AI=$2; AM=$3
set -- $(grep "^$name " "$PF"); [ "$#" -eq 3 ] || { echo "NOISE_DRIVER_REFUSED $name not in the plan"; exit 3; }; lo=$2; hi=$3
echo "SHARE_DRIVER_START host $HOST seed $SD set $AI amplitude $AM m mode $MODE segment $name out $OUT ledgers $LED gpu $G $(date -Iseconds)"
mkdir -p "$OUT/writing_133" "$LED" 2>/dev/null && [ -w "$OUT/writing_133" ] || { echo "NOISE_DRIVER_NAS_DOWN $OUT next $name $(date -Iseconds)"; exit 0; }
[ -e "$OUT/$name" ] && { echo "NOISE_DRIVER_REFUSED $OUT/$name exists already"; exit 3; }
[ -e "$T/HOLD_NEW_SEGMENTS" ] && { echo "NOISE_DRIVER_HOLD next $name $(date -Iseconds)"; exit 0; }
[ -e "$T/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE next $name $(date -Iseconds)"; exit 0; }
if [ "$DC" = 1 ]; then
  dp=$(pgrep -u thsxw -f "${DENSE_PATTERN:-[r]un_ledger_133|[p]redict_ledger_133}" | tr '\n' ' ')
  [ -n "$dp" ] && { echo "NOISE_DRIVER_DENSE_SEEN pids $dp next $name $(date -Iseconds)"; exit 0; }
fi
m=na
if [ "$MODE" = real ]; then
  m=$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')
  [ "$m" -ge 12288 ] || { echo "NOISE_DRIVER_GPU_LOW free_mib $m next $name $(date -Iseconds)"; exit 0; }
fi
av=$(df -B1 --output=avail "$OUT" | tail -n 1 | tr -d ' '); [ "${av:-0}" -ge "${NAS_FLOOR:-500000000000}" ] || { echo "NOISE_DRIVER_SPACE_LOW nas_avail ${av:-none} next $name $(date -Iseconds)"; exit 0; }
R=$OUT/writing_133/$name; t0=$(date -Iseconds)
echo "NOISE_SEGMENT_START $name range $lo $hi seed $SD amplitude $AM host $HOST free_mib $m nas_avail $av $t0"
apps APPS_BEFORE
if [ "$MODE" = real ]; then
  CUDA_VISIBLE_DEVICES="$G" runtime/bin/python -Bu tools/noise_share.py "$D" "$R" "$SD" "$AI" "$AM" "$lo" "$hi" "$T/STOP_NOW" "$LED"
else
  CUDA_VISIBLE_DEVICES="" runtime/bin/python -Bu tools/noise_share.py "$D" "$R" "$SD" "$AI" "$AM" "$lo" "$hi" "$T/STOP_NOW" "$LED" synthetic
fi
rc=$?
apps APPS_AFTER
echo "NOISE_SEGMENT_EXIT $name rc $rc $(date -Iseconds)"
[ "$rc" -eq 0 ] || exit 0
[ -e "$T/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE after $name $(date -Iseconds)"; exit 0; }
printf '{"host": "%s", "hostname": "%s", "gpu": "%s", "mode": "%s", "seed": "%s", "amplitude_m": "%s", "segment": "%s", "range": [%d, %d], "started": "%s", "ended": "%s", "rc": %d}\n' \
  "$HOST" "$(hostname)" "$G" "$MODE" "$SD" "$AM" "$name" "$lo" "$hi" "$t0" "$(date -Iseconds)" "$rc" > "$R/SEGMENT_HOST_$(date +%Y%m%dT%H%M%S).json"
export D R V OUT name SD AI AM
nohup setsid bash -c 'runtime/bin/python -I -B "$V" "$D" "$R" "$SD" "$AI" "$AM" || exit 3
  [ ! -e "$OUT/$name" ] && mv "$R" "$OUT/$name" && echo "SHARE_PLACED $OUT/$name $(date -Iseconds)" || { echo "SEG_VERIFY_FAILED not renamed to $OUT/$name"; exit 3; }' > "$LED/finish.log" 2>&1 < /dev/null &
echo "VERIFY_SUBMITTED $name pid $!"
