set -u
# CL1017-17 triggers 2 (133) and 4 (139), r3 (supersedes trig_s08_r2.sh c1f04d4e, never sent): on 133 it starts
# run_s08_133_B_r3.sh (root-space check added). r2 superseded trig_s08_r1.sh 62138e7e. Run inside tmux.
# Terminal (supplement CL1017-04 as read on the NAS, supplement CL1017-17 2.2): exactly one
# epoch=040-*.ckpt.replica.tensor_digests.json under NAS/20261008, its replica present, replica name and size unchanged
# between two checks INTERVAL apart. Then, before anything is changed: fill_s08_r2.py check on the NAS receipt (seed
# identity, 241 path of the staged attempt, staged run configuration digest); a refusal ends the trigger with noise
# untouched. Then noise/HOLD_NEW_SEGMENTS and noise/STOP_NOW in the host's noise folder (the running segment stops at a
# window boundary, reply CL1017-15) and a wait for the noise, zero-check and driver processes of this account to exit;
# then the create-once lock locks/s08_start (mkdir) in the 08 runtime folder; on 133 also the noise folder's
# locks/certB_start, so trigger 1 can no longer fire; TERMINAL_SEEN.json; the replica and receipt copied from the NAS
# into the 08 runtime, digest compared with the NAS copy; fill_s08_r2.py fill; the host's run script (139: formal ledger,
# certificate part A, merge, read-back; 133: certificate part B and its NAS copy). Checks every INTERVAL s (60); gives
# up after LIMIT_S (36 h). An existing lock ends it without firing. Sends no signal; deletes nothing.
# Rehearsal: TRIG_* variables, and TRIG_STUBS names a file that redefines run_main.
HOST=${TRIG_HOST:?133 or 139}
case "$HOST" in
  139) R8=${TRIG_R8:-/var/tmp/thsxw_mtr_womd08_139_20261212}; NZ=${TRIG_NZ:-/var/tmp/thsxw_mtr_womd07_139_noise_20261212}; RUN=run_s08_139_r2.sh ;;
  133) R8=${TRIG_R8:-/var/tmp/thsxw_mtr_womd08_133_20261212}; NZ=${TRIG_NZ:-/var/tmp/thsxw_mtr_womd07_133_20261211}; RUN=run_s08_133_B_r3.sh ;;
  *) echo "bad host"; exit 3 ;;
esac
NAS8=${TRIG_NAS8:-/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261008}
NOISE_PAT=${TRIG_NOISE_PAT:-tools/[n]oise_s07_133\.py|tools/[n]oise_driver_r5\.sh|tools/[z]ero_n2_s07_133\.py}
INTERVAL=${TRIG_INTERVAL:-60}; LIMIT_S=${TRIG_LIMIT_S:-129600}; NOISE_WAIT_S=${TRIG_NOISE_WAIT_S:-3600}
PY=${TRIG_PY:-$R8/s07/runtime/bin/python}
cd "$R8" || exit 3
log() { echo "$(date -Iseconds) $*"; }
run_main() { bash "$R8/$RUN"; }
[ -n "${TRIG_STUBS:-}" ] && . "$TRIG_STUBS"
log "TRIG_S08_START host $HOST r8 $R8 nas $NAS8 interval $INTERVAL limit_s $LIMIT_S pid $$"
end=$(( $(date +%s) + LIMIT_S )); i=0; last=""
while :; do
  [ -d locks/s08_start ] && { log "TRIG_S08_NOT_FIRED lock exists"; exit 0; }
  rc=$(timeout 60 ls "$NAS8"/ 2>/dev/null | grep '^epoch=040-.*\.ckpt\.replica\.tensor_digests\.json$')
  nr=$(printf '%s' "$rc" | grep -c . || true)
  cur=""
  if [ "$nr" = 1 ]; then
    rep=$NAS8/${rc%.tensor_digests.json}
    [ -f "$rep" ] && cur="$(basename "$rep") $(timeout 60 stat -c %s "$rep")"
  elif [ "$nr" -gt 1 ]; then log "TRIG_S08_STOP more than one epoch-40 receipt on the NAS: report"; exit 0; fi
  if [ -n "$cur" ] && [ "$cur" = "$last" ]; then break; fi
  last=$cur
  [ "$(date +%s)" -ge "$end" ] && { log "TRIG_S08_GAVE_UP no stable epoch-40 replica with its receipt within $LIMIT_S s"; exit 0; }
  [ $((i % 30)) -eq 0 ] && log "TRIG_S08_WAIT receipts $nr replica ${cur:-none}"
  i=$((i+1)); sleep "$INTERVAL"
done
seen=$(date +%s)
name=$(basename "$rep" .replica)
log "TRIG_S08_TERMINAL_SEEN $cur"
"$PY" -I -B "$R8/fill_s08_r2.py" check "$R8" "$rep.tensor_digests.json" "$name" || { log "TRIG_S08_STOP receipt check refused, noise untouched: report"; exit 0; }
mkdir -p "$NZ/noise"
touch "$NZ/noise/HOLD_NEW_SEGMENTS" "$NZ/noise/STOP_NOW"
log "TRIG_S08_NOISE_STOP_PLACED $NZ/noise/STOP_NOW"
w=0
while pgrep -u "$(id -un)" -f "$NOISE_PAT" > /dev/null; do
  [ "$w" -ge "$NOISE_WAIT_S" ] && { log "TRIG_S08_STOP noise still running after $NOISE_WAIT_S s: report"; exit 0; }
  sleep 10; w=$((w+10))
done
log "TRIG_S08_NOISE_CLEAR after ${w} s"
mkdir -p locks
mkdir locks/s08_start 2>/dev/null || { log "TRIG_S08_NOT_FIRED lock taken just now"; exit 0; }
echo "trigger s08 host $HOST $(hostname) $(date -Iseconds) pid $$" > locks/s08_start/holder.txt
[ "$HOST" = 133 ] && mkdir -p "$NZ/locks/certB_start"
log "TRIG_S08_LOCKED locks/s08_start"
printf '{"seen_epoch": %s, "seen": "%s", "replica": "%s", "host": "%s"}\n' "$seen" "$(date -d @"$seen" -Iseconds)" "$cur" "$HOST" > TERMINAL_SEEN.json
test ! -e "$R8/$name.replica" && test ! -e production_s08.py || { log "TRIG_S08_STOP runtime already has a replica or production_s08.py: report"; exit 0; }
cp "$rep" "$R8/$name.replica.copying" && cp "$rep.tensor_digests.json" "$R8/$name.replica.tensor_digests.json" \
  && mv "$R8/$name.replica.copying" "$R8/$name.replica" || { log "TRIG_S08_STOP copy from the NAS failed: report"; exit 0; }
a=$(sha256sum < "$rep" | cut -d' ' -f1); b=$(sha256sum < "$R8/$name.replica" | cut -d' ' -f1)
[ "$a" = "$b" ] || { log "TRIG_S08_STOP local copy digest $b differs from the NAS replica $a: report"; exit 0; }
log "TRIG_S08_COPIED $name.replica sha256 $b"
"$PY" -I -B "$R8/fill_s08_r2.py" fill "$R8" "$name" || { log "TRIG_S08_STOP fill refused: report"; exit 0; }
log "TRIG_S08_FIRED $RUN starts"
run_main
log "TRIG_S08_RUN_RETURNED $?"
