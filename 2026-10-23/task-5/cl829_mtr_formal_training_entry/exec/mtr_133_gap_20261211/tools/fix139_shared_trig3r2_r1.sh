set -eu
# CL1017-17 on 139: trigger 3 r2 (acceptance plan r2 section 1). (1) installs tools trig139_noise_r2.sh into N/trig, (2)
# starts one detached job that rehearses it on CPU stand-ins (cases A B C D E F H J K), (3) only if all pass: copies the
# seed-07 runtime's shared folder into N/shared.copying, compares per-file SHA-256 lists, renames the N/shared symlink to
# N/shared.symlink_retired_20261212 and the copy to N/shared, checks the anchors path resolves to itself, and (4) starts
# tmux session cl1017_t139, window trig3r2. Deletes nothing; no signal; no card in the rehearsal; seed-07 runtime only read.
umask 077
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
cd "$N"
date -Iseconds
test -L shared && test ! -e shared.symlink_retired_20261212 && test ! -e shared.copying && test ! -e locks/noise_start_r2 && test ! -e zero_n2_02
if pgrep -u thsxw -f 'trig139_noise|zero_n2_s07|noise_driver_r5|noise_s07_133' > /dev/null; then echo "FIX_REFUSED own noise or trigger process alive"; exit 3; fi
cat > trig/trig139_noise_r2.sh <<'PAYLOADEOF'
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
PAYLOADEOF
test "$(sha256sum trig/trig139_noise_r2.sh | cut -d' ' -f1)" = 7479cc380b73775620de5631b89a848028ef3a3b6318ce2800aa1c3e6aff9fd9 || { echo "INSTALL_DIGEST_MISMATCH"; exit 3; }
echo "INSTALL_OK trig139_noise_r2.sh 7479cc380b73775620de5631b89a848028ef3a3b6318ce2800aa1c3e6aff9fd9"
cat > trig/fix_job_r2.sh <<'JOBEOF'
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
cd "$N"
echo "JOB_START $(date -Iseconds)"
B="$N/trig/rehearsal_t3r2"; mkdir -p "$B"
cat > "$B/stubs.sh" <<'STEOF'
run_zero() { mkdir -p "$ZN"; echo "ZERO_N2_COMPLETE {\"all_windows_bitwise_equal\": ${ZB:-true}, \"controls_failed_as_required\": true, \"mode\": \"real\"}"; }
run_driver() { echo "DRIVER_STUB_RAN $(date -Iseconds)" >> driver_runs.txt; echo "stub driver"; }
STEOF
mk() { mkdir -p "$B/$1/n/noise" "$B/$1/n/locks" "$B/$1/r"; : > "$B/$1/r/production.log"; }
go() { c=$1; shift; env "$@" TRIG_N="$B/$c/n" TRIG_R="$B/$c/r" TRIG_MODE=rehearsal TRIG_STUBS="$B/stubs.sh" TRIG_INTERVAL=1 TRIG_LIMIT_S=4 \
  TRIG_PROD_PAT='[r]ehearsal_prod_s07' TRIG_S08_PAT='[r]ehearsal_wmd8x' bash trig/trig139_noise_r2.sh >> "$B/$c/trig.log" 2>&1; }
PASS="READBACK_PASS certificate 5858 3150786"
mk A; echo "$PASS" > "$B/A/r/production.log"; mkdir "$B/A/n/locks/noise_start"; go A; go A
mk B; go B
mk C; echo "$PASS" > "$B/C/r/production.log"; ( exec -a rehearsal_prod_s07 sleep 8 ) & go C
mk D; echo "$PASS" > "$B/D/r/production.log"; mkdir "$B/D/n/locks/noise_start_r2"; go D
mk E; echo "$PASS" > "$B/E/r/production.log"; go E ZB=false
mk F; echo "$PASS" > "$B/F/r/production.log"; touch "$B/F/n/noise/HOLD_NEW_SEGMENTS"; go F
mk H; echo "READBACK_FAIL certificate 5858 3150786" > "$B/H/r/production.log"; go H
mk J; echo "$PASS" > "$B/J/r/production.log"; ( exec -a rehearsal_wmd8x sleep 8 ) & go J
mk K; echo "$PASS" > "$B/K/r/production.log"; mkdir "$B/K/linktarget"; ln -s "$B/K/linktarget" "$B/K/n/shared"; go K
sleep 9
ok=1
check() { c=$1; want_runs=$2; want_lock=$3; key=$4
  runs=$(cat "$B/$c/n/driver_runs.txt" 2>/dev/null | wc -l); lock=0; [ -d "$B/$c/n/locks/noise_start_r2" ] && lock=1
  k=0; grep -q "$key" "$B/$c/trig.log" && k=1
  if [ "$runs" = "$want_runs" ] && [ "$lock" = "$want_lock" ] && [ "$k" = 1 ]; then r=PASS; else r=FAIL; ok=0; fi
  echo "CASE $c $r driver_runs $runs (want $want_runs) lock $lock (want $want_lock) key '$key' found $k"; }
check A 1 1 "TRIG3_NOT_FIRED lock exists"
grep -c TRIG3_FIRED "$B/A/trig.log" | sed 's/^/CASE A fired_lines /'
check B 0 0 "TRIG3_GAVE_UP"
check C 0 0 "TRIG3_GAVE_UP"
check D 0 1 "TRIG3_NOT_FIRED lock exists"
check E 0 1 "TRIG3_NOT_FIRED zero check did not pass"
check F 0 0 "TRIG3_NOT_FIRED hold file"
check H 0 0 "TRIG3_NOT_FIRED read-back not a pass"
check J 0 0 "TRIG3_NOT_FIRED a seed-08 process is alive"
check K 0 0 "TRIG3_NOT_FIRED shared is a symlink"
[ "$(grep -c TRIG3_FIRED "$B/A/trig.log")" = 1 ] || ok=0
[ "$ok" = 1 ] || { echo "REHEARSAL_FAIL: shared not replaced, no tmux started $(date -Iseconds)"; exit 0; }
echo "REHEARSAL_PASS $(date -Iseconds)"
REAL=$(readlink -f shared)
[ "$REAL" = /var/tmp/thsxw_mtr_womd07_139_20261210/shared ] || { echo "FIX_STOP shared points to $REAL"; exit 0; }
cp -a "$REAL" shared.copying
(cd "$REAL" && find . -type f -print | LC_ALL=C sort | xargs -d '\n' sha256sum) > trig/shared_real_r2.sha
(cd shared.copying && find . -type f -print | LC_ALL=C sort | xargs -d '\n' sha256sum) > trig/shared_copy_r2.sha
nl=$(find shared.copying -type l | wc -l)
echo "SHARED_LISTS real $(wc -l < trig/shared_real_r2.sha) copy $(wc -l < trig/shared_copy_r2.sha) links_in_copy $nl list_sha $(sha256sum < trig/shared_real_r2.sha | cut -c1-16) $(sha256sum < trig/shared_copy_r2.sha | cut -c1-16)"
if ! cmp -s trig/shared_real_r2.sha trig/shared_copy_r2.sha || [ "$nl" != 0 ]; then
  mv shared.copying "shared.copy_mismatch_$(date +%Y%m%dT%H%M%S)"; echo "FIX_STOP copy differs: symlink kept, no tmux"; exit 0; fi
mv shared shared.symlink_retired_20261212
mv shared.copying shared
a=$N/shared/intention_A.pkl
[ "$(readlink -f "$a")" = "$a" ] && [ ! -L shared ] || { echo "FIX_STOP anchors path does not resolve to itself"; exit 0; }
echo "SHARED_REPLACED $(date -Iseconds) anchors $(sha256sum < "$a" | cut -d' ' -f1)"
tmux new-session -d -s cl1017_t139 -n trig3r2 "bash $N/trig/trig139_noise_r2.sh 2>&1 | tee -a $N/trig/noise_r2.log"
sleep 3
tmux ls; tail -n 3 trig/noise_r2.log
echo "JOB_DONE $(date -Iseconds)"
JOBEOF
nohup setsid bash trig/fix_job_r2.sh > trig/fix_job_r2.log 2>&1 < /dev/null &
echo "FIX_JOB_SUBMITTED $!"
sleep 40
cut -c1-250 trig/fix_job_r2.log
echo CL1017_17_FIX139_END
