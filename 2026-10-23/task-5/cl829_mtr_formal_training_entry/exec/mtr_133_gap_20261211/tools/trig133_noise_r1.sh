set -u
# CL1017-17 trigger 1 on 133, run inside tmux: the seed-06 middle processes have exited and both markers are present
# (supplement CL1017-08; presence only, no seed-06 content printed) -> tools/noise_launch_133_r5.sh, which repeats every
# check of its own and starts the noise driver r5 detached. Checks every INTERVAL s (120), gives up after LIMIT_S (14 h);
# log on stdout (tmux pipes it to trig/noise.log). Fires at most once: before calling the launcher it creates
# locks/noise_start with mkdir (atomic); an existing lock ends it without firing. Ends without firing once step 3 has
# begun (locks/certB_start, supplement CL1017-13), on noise/HOLD_NEW_SEGMENTS or noise/STOP_NOW, or when a DenseTNT ledger
# process of this account is alive or noise/DENSE08_SEEN exists. Touches no process; reads no seed-06 file content.
# Rehearsal: TRIG_STUBS names a file that redefines run_launcher; the paths and patterns come from TRIG_* variables.
D=${TRIG_D:-/var/tmp/thsxw_mtr_womd07_133_20261211}
M=${TRIG_M:-/mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210}
Q=${TRIG_Q:-/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_133_middle_stage_20261210/computed}
S06_PAT=${TRIG_S06_PAT:-certificate_middle_20261210/[r]un_middle.py|certificate_tail_5109_5858_20261210/[s]egment.py}
DENSE_PAT=${TRIG_DENSE_PAT:-[r]un_ledger_133|[p]redict_ledger_133}
INTERVAL=${TRIG_INTERVAL:-120}; LIMIT_S=${TRIG_LIMIT_S:-50400}
cd "$D" || exit 3
log() { echo "$(date -Iseconds) $*"; }
run_launcher() { bash tools/noise_launch_133_r5.sh; }
[ -n "${TRIG_STUBS:-}" ] && . "$TRIG_STUBS"
blocked() {
  [ -d locks/noise_start ] && { log "TRIG1_NOT_FIRED lock exists"; return 0; }
  [ -d locks/certB_start ] && { log "TRIG1_NOT_FIRED step 3 has begun (certificate B lock)"; return 0; }
  [ -e noise/HOLD_NEW_SEGMENTS ] && { log "TRIG1_NOT_FIRED hold file"; return 0; }
  [ -e noise/STOP_NOW ] && { log "TRIG1_NOT_FIRED stop file"; return 0; }
  [ -e noise/DENSE08_SEEN ] && { log "TRIG1_NOT_FIRED DenseTNT seen marker"; return 0; }
  pgrep -u thsxw -f "$DENSE_PAT" > /dev/null && { log "TRIG1_NOT_FIRED a DenseTNT ledger process is alive"; return 0; }
  return 1; }
markers() {
  dl=$(grep -c '^S06_MIDDLE_DONE' "$M/run.log" 2>/dev/null || true); dl=${dl:-0}
  mv=0; [ -e "$Q/MIDDLE_VERIFIED.json" ] && mv=1
  sg=0; sa=0
  for s in "$Q"/w[0-9][0-9][0-9][0-9]-[0-9][0-9][0-9][0-9]; do [ -d "$s" ] || continue; sg=$((sg+1)); [ -e "$s/ARCHIVE_VERIFIED.json" ] && sa=$((sa+1)); done
  ip=$(find "$Q" -maxdepth 1 -name '*.inprogress' 2>/dev/null | wc -l)
  mk="done_lines $dl middle_verified $mv segments $sg archive_verified $sa inprogress $ip"
  [ "$dl" -ge 1 ] && [ "$mv" -eq 1 ] && [ "$sg" -ge 1 ] && [ "$sa" -eq "$sg" ] && [ "$ip" -eq 0 ]; }
log "TRIG1_START d $D interval $INTERVAL limit_s $LIMIT_S pid $$"
end=$(( $(date +%s) + LIMIT_S )); i=0
while :; do
  blocked && exit 0
  pp=$(pgrep -u thsxw -f "$S06_PAT" | tr '\n' ' ')
  mk="not read (seed-06 processes alive)"
  if [ -z "$pp" ] && markers; then break; fi
  [ "$(date +%s)" -ge "$end" ] && { log "TRIG1_GAVE_UP within $LIMIT_S s: seed-06 pids ${pp:-none}; markers $mk"; exit 0; }
  [ $((i % 5)) -eq 0 ] && log "TRIG1_WAIT seed-06 pids ${pp:-none}; markers $mk"
  i=$((i+1)); sleep "$INTERVAL"
done
mkdir -p locks
mkdir locks/noise_start 2>/dev/null || { log "TRIG1_NOT_FIRED lock taken just now"; exit 0; }
echo "trigger1 $(hostname) $(date -Iseconds) pid $$" > locks/noise_start/holder.txt
log "TRIG1_FIRED markers $mk; lock locks/noise_start created; launcher r5 starts"
run_launcher
log "TRIG1_LAUNCHER_RC $?"
