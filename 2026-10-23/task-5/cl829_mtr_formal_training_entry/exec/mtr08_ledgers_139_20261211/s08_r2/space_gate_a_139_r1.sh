set -u
# Seed-08 certificate part A on 139: space gate (owner's instruction 2026-12-12, "part A waits until the free space is
# enough"). Run inside tmux beside the trigger; trigger, run script and Python files are not changed. It only uses the
# package's own stop file R8/STOP_A, which part A reads before every window:
#   hold     STOP_A present and the formal ledger on disk: STOP_A is renamed into gate_a/ once
#            free >= (NEED - bytes already in certificate_A and certificate_B_copy) + MARGIN.
#   low      STOP_A absent, the run alive and free < MARGIN: STOP_A is created again, part A stops at its window boundary.
#   continue the run ended because part A stopped on the stop file, and the space is enough again: the tail of
#            run_s08_139_r2.sh (run_s08_139_A_continue_r1.sh) is started, once (lock locks/a_continue).
# NEED 55,040,122,515 B: the seed-07 certificate folder on 139 (same 5858 windows and 3,150,786 actions), read 12-12 13:02.
# MARGIN 6,588,027,590 B: how far the free space fell between 03:12 and 13:02 on 12-12 with nothing of this line running.
# Sends no signal, deletes nothing. GATE_* variables are for the CPU rehearsal.
R8=${GATE_R8:-/var/tmp/thsxw_mtr_womd08_139_20261212}
NEED=${GATE_NEED:-55040122515}; MARGIN=${GATE_MARGIN:-6588027590}
INTERVAL=${GATE_INTERVAL:-20}; LIMIT_S=${GATE_LIMIT_S:-259200}
CONT=${GATE_CONT:-$R8/gate_a/run_s08_139_A_continue_r1.sh}
cd "$R8" || exit 3
log() { echo "$(date -Iseconds) $*"; }
free() { if [ -n "${GATE_FREE_FILE:-}" ]; then cat "$GATE_FREE_FILE"; else df -B1 --output=avail "$R8" | tail -n 1 | tr -d ' '; fi; }
used() { s=0; for d in production/certificate_A production/certificate_B_copy; do [ -d "$d" ] && s=$((s + $(du -sb "$d" | cut -f1))); done; echo "$s"; }
run_alive() { pgrep -u "$(id -un)" -f "$R8/[r]un_s08_139_r2\.sh|$R8/gate_a/[r]un_s08_139_A_continue_r1\.sh" > /dev/null; }
stopped() { cat trig/s08.log gate_a/continue.log 2>/dev/null | grep '^PART_END A ' | tail -n 1 | grep -q '^PART_END A stopped '; }
log "GATE_A_START r8 $R8 need $NEED margin $MARGIN interval $INTERVAL free $(free) pid $$"
end=$(( $(date +%s) + LIMIT_S )); i=0
while :; do
  [ -s production/certificate/READBACK.json ] && { log "GATE_A_DONE certificate read back"; exit 0; }
  [ "$(date +%s)" -ge "$end" ] && { log "GATE_A_GAVE_UP after $LIMIT_S s: report"; exit 0; }
  if [ ! -s production/formal/LEDGER.jsonl ]; then
    [ $((i % 90)) -eq 0 ] && log "GATE_A_WAIT formal ledger not on disk yet, free $(free)"
  else
    f=$(free); rem=$((NEED - $(used))); [ "$rem" -lt 0 ] && rem=0
    if [ -e STOP_A ]; then
      if [ "$f" -ge $((rem + MARGIN)) ]; then
        mv STOP_A "gate_a/STOP_A.released_$(date +%Y%m%dT%H%M%S)" && log "GATE_A_RELEASED free $f needed $rem margin $MARGIN"
      elif [ $((i % 90)) -eq 0 ]; then log "GATE_A_HOLD free $f needed $rem margin $MARGIN"; fi
    elif run_alive; then
      if [ "$f" -lt "$MARGIN" ]; then : > STOP_A; log "GATE_A_LOW_SPACE_STOP free $f below $MARGIN, STOP_A placed"; fi
    else
      sleep 2
      [ -s production/certificate/READBACK.json ] && continue
      run_alive && continue
      if [ -s production/formal/READBACK.json ] && stopped; then
        mkdir locks/a_continue 2>/dev/null || { log "GATE_A_REPORT part A stopped again, the one continuation is used"; exit 0; }
        log "GATE_A_CONTINUE $CONT starts, free $f needed $rem"
        bash "$CONT" >> gate_a/continue.log 2>&1 &
        sleep 2
      else log "GATE_A_REPORT the run ended and part A was not stopped by STOP_A: no continuation"; exit 0; fi
    fi
  fi
  i=$((i+1)); sleep "$INTERVAL"
done
