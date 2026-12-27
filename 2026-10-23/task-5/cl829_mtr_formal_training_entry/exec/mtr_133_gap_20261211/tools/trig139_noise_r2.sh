set -u
# r2 supersedes trig139_noise_r1.sh (300bd339). r1 fired at 00:09:40 (139 clock) and its zero check exited 1: the bound()
# check of the training entry package (mtr_runtime.py:41-45) requires resolve(path) == path, and N/shared was a symlink
# to the seed-07 runtime's shared. N/shared is now a real copy (same 1801 files, digests compared at the copy). r2 uses
# its own lock locks/noise_start_r2 and zero output zero_n2_02 (r1's lock and zero_n2_01 stay as they are), and does not
# fire while N/shared is a symlink. Everything else as r1.
# CL1017-17 trigger 3 on 139, run inside tmux: the seed-07 certificate read back as a pass and its processes gone -> the
# zero-amplitude check on the 32 windows -> only when every window is bitwise equal, both controls failed and the mode is
# real: the noise driver r5 on the allotment ALLOT_139_r1 (no NAS copy; the NAS is read-only on 139). Replaces the 12-11
# 23:54 setsid waiter (launch_139_noise_r1.sh aed186df), which is retired first by its own hold-file rule.
# Checks every INTERVAL s (60), gives up after LIMIT_S (8 h); log on stdout (tmux pipes it to N/trig/noise.log).
# Fires at most once: before the zero check it creates N/locks/noise_start with mkdir (atomic, one creation only); an
# existing lock ends it without firing. Ends without firing on noise/HOLD_NEW_SEGMENTS or noise/STOP_NOW, a seed-08
# process of this account, or a read-back line that is not the pass. Touches no other account's process; no labels.
# Rehearsal: TRIG_STUBS names a file that redefines run_zero and run_driver; TRIG_MODE=rehearsal skips the card.
N=${TRIG_N:-/var/tmp/thsxw_mtr_womd07_139_noise_20261212}
R=${TRIG_R:-/var/tmp/thsxw_mtr_womd07_139_20261210}
PROD_PAT=${TRIG_PROD_PAT:-[p]roduction_s07\.py|[r]un_s07\.sh}
S08_PAT=${TRIG_S08_PAT:-[w]omd08}
INTERVAL=${TRIG_INTERVAL:-60}; LIMIT_S=${TRIG_LIMIT_S:-28800}; MODE=${TRIG_MODE:-real}
ZN=${TRIG_ZNAME:-zero_n2_02}; LK=${TRIG_LOCK:-noise_start_r2}
PASS_LINE="READBACK_PASS certificate 5858 3150786"
cd "$N" || exit 3
log() { echo "$(date -Iseconds) $*"; }
apps() { [ "$MODE" = real ] || return 0; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "$1 $p,$m,$o"; done; }
run_zero() {
  export PYTHONPATH="$N/shared/code/derived:$N/shared/repos/MetaDrive:$N/shared/repos/ScenarioNet:$N/tools"
  export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
  CUDA_VISIBLE_DEVICES="$G" runtime/bin/python -Bu tools/zero_n2_s07_133.py real "$N" tools/ZERO_N2_WINDOWS_32.json "$ZN"
}
run_driver() {
  NOISE_D="$N" NOISE_HOST=139 NOISE_ALLOT=tools/ALLOT_139_r1.txt PLAN_SHA=7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf \
    NAS_PARENT= DENSE_CHECK=0 NOISE_ROOT=noise NOISE_MODE=real bash tools/noise_driver_r5.sh
}
[ -n "${TRIG_STUBS:-}" ] && . "$TRIG_STUBS"
blocked() {
  [ -d "locks/$LK" ] && { log "TRIG3_NOT_FIRED lock exists"; return 0; }
  [ -L shared ] && { log "TRIG3_NOT_FIRED shared is a symlink"; return 0; }
  [ -e noise/HOLD_NEW_SEGMENTS ] && { log "TRIG3_NOT_FIRED hold file"; return 0; }
  [ -e noise/STOP_NOW ] && { log "TRIG3_NOT_FIRED stop file"; return 0; }
  pgrep -u thsxw -f "$S08_PAT" > /dev/null && { log "TRIG3_NOT_FIRED a seed-08 process is alive"; return 0; }
  return 1; }
G=na; [ "$MODE" = real ] && G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
log "TRIG3_START mode $MODE n $N interval $INTERVAL limit_s $LIMIT_S gpu $G pid $$"
end=$(( $(date +%s) + LIMIT_S )); i=0
while :; do
  blocked && exit 0
  rb=$(grep -E '^READBACK_[A-Z]+ certificate' "$R/production.log" 2>/dev/null | tail -n 1)
  if [ -n "$rb" ] && [ "$rb" != "$PASS_LINE" ]; then log "TRIG3_NOT_FIRED read-back not a pass: $rb"; exit 0; fi
  if [ -n "$rb" ]; then
    pp=$(pgrep -u thsxw -f "$PROD_PAT" | tr '\n' ' ')
    [ -z "$pp" ] && break
  fi
  [ "$(date +%s)" -ge "$end" ] && { log "TRIG3_GAVE_UP conditions not met within $LIMIT_S s (readback ${rb:-none}, production ${pp:-none})"; exit 0; }
  [ $((i % 10)) -eq 0 ] && log "TRIG3_WAIT readback ${rb:-none} production ${pp:-n/a}"
  i=$((i+1)); sleep "$INTERVAL"
done
mkdir -p locks
mkdir "locks/$LK" 2>/dev/null || { log "TRIG3_NOT_FIRED lock taken just now"; exit 0; }
echo "trigger3 r2 $(hostname) $(date -Iseconds) pid $$" > "locks/$LK/holder.txt"
log "TRIG3_CONDITIONS_MET $rb; lock locks/$LK created"
if [ -e "$ZN.log" ] && grep -q '^ZERO_N2_COMPLETE' "$ZN.log"; then
  log "TRIG3_ZERO_REUSED $ZN.log already complete"
elif [ -e "$ZN" ] || [ -e "$ZN.log" ]; then
  log "TRIG3_STOP zero output present without its completion line: report, no noise"; exit 0
else
  if [ "$MODE" = real ]; then
    for k in $(seq 0 120); do
      m="$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')"
      [ "$m" -ge 12288 ] && break
      [ "$k" -eq 120 ] && { log "TRIG3_ZERO_GAVE_UP card below 12288 MiB for 120 min"; exit 0; }
      log "TRIG3_ZERO_WAIT free_mib $m"; sleep 60
    done
  fi
  log "TRIG3_ZERO_RUN_START"
  apps APPS_BEFORE
  run_zero > "$ZN.log" 2>&1
  log "TRIG3_ZERO_EXIT $?"
  apps APPS_AFTER
fi
c=$(grep '^ZERO_N2_COMPLETE' "$ZN.log")
echo "$c" | cut -c1-600
echo "$c" | grep -q '"all_windows_bitwise_equal": true' || { log "TRIG3_NOT_FIRED zero check did not pass: no noise"; exit 0; }
echo "$c" | grep -q '"controls_failed_as_required": true' || { log "TRIG3_NOT_FIRED zero controls did not fail: no noise"; exit 0; }
echo "$c" | grep -q '"mode": "real"' || { log "TRIG3_NOT_FIRED zero check was not the real run: no noise"; exit 0; }
[ -e noise/HOLD_NEW_SEGMENTS ] || [ -e noise/STOP_NOW ] && { log "TRIG3_NOT_FIRED hold or stop file after the zero check"; exit 0; }
[ -e noise/driver.log ] && { log "TRIG3_NOT_FIRED noise/driver.log already exists"; exit 0; }
log "TRIG3_FIRED noise driver r5 starts"
run_driver > noise/driver.log 2>&1
log "TRIG3_DRIVER_RETURNED $?"
