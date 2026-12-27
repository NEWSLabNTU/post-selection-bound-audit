set -eu
# CL1017-17 on 133: install trigger 1 (trig133_noise_r1.sh) and start one detached install job that rehearses it on CPU
# stand-ins (11 cases: fires once and a rerun does not; seed-06 process alive; MIDDLE_VERIFIED missing; a segment without
# ARCHIVE_VERIFIED; no done line; an .inprogress file; lock exists; DenseTNT process alive; certificate B lock; DenseTNT
# seen marker; hold file) and, only if every case gives its expected result, starts tmux session cl1017_t133, window
# trig1. The launcher is a stub in the rehearsal; no card, no labels, no seed-06 file read in the rehearsal.
umask 077
D=/var/tmp/thsxw_mtr_womd07_133_20261211
cd "$D"
date -Iseconds
command -v tmux > /dev/null || { echo "INSTALL_REFUSED tmux not found"; exit 3; }
test ! -e trig && test ! -e locks/noise_start && test -e tools/noise_launch_133_r5.sh -o ! -e tools/noise_launch_133_r5.sh
mkdir trig
cat > trig/trig133_noise_r1.sh <<'PAYLOADEOF'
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
PAYLOADEOF
cat > trig/noise_launch_133_r5.sh <<'PAYLOADEOF'
set -eu
# CL1017-07 step 2 launcher on 133, r5 (r4 0475cbc6 never sent). Changes from r4, per supplement CL1017-14 and reply
# CL1017-15: starts driver r5 (one plan shared with 139, this host runs the allotment tools/ALLOT_133_r1.txt, from the
# back; host receipt per segment; a STOP_NOW file stops a running segment at a window boundary), writes the named
# reserves noise/RESERVE.json for space gate r2 if absent (the DenseTNT 07 ledger directory 29,016,860,839 B and the 08
# certificate B part 55,027,705,840 B, the same two terms as r4), and copies to the shared NAS folder
# s07_noise_0p1m_20261212/segments with NAS copy r2. r4 header follows. Changes from r3, per supplement CL1017-13: starts driver
# r3 (no new segment once a DenseTNT ledger process has been seen) and refuses while a DenseTNT ledger process is alive
# or noise/DENSE08_SEEN exists (process table only). r3 header follows. Changes from r2, per supplement CL1017-10: starts driver
# r2 (root space gate before each segment, NAS copy after each), checks the digests of the new tools, and writes the
# 08 certificate B reserve noise/B_RESERVE_BYTES if absent: 55,027,705,840 B, the seed-07 formal ledger directory on 139
# (the 08 certificate covers the same 5858 windows and 3,150,786 actions; B is a part of it). Otherwise as r2: refuses
# unless step 1 passed, no seed-06 certificate process or noise driver is alive, and the seed-06 middle markers are
# present (presence only; no seed-06 file content printed).
umask 077
D=/var/tmp/thsxw_mtr_womd07_133_20261211
M=/mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210
Q=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_133_middle_stage_20261210/computed
NASP=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_0p1m_20261212/segments
cd "$D"
date -Iseconds
while read -r f h; do
  test "$(sha256sum "tools/$f" | cut -d' ' -f1)" = "$h" || { echo "NOISE_REFUSED tool digest differs: $f"; exit 3; }
done <<'LIST'
noise_driver_r5.sh c27dca0eb68d1e2d4e6e87dd366ce69d3d2a00698f8f4c4e7954b88518e2bfe6
noise_s07_133.py b0cc10eb2908bfb997c6e1b0f33e8981c42837e0947e311190c39e1b98138e5a
space_gate_r2.py b4acb186c048196c15e6c9afd1d7de393b29006bef1f594959f5b03fa16b107b
verify_seg_133.py 20bce9723def9b020cb6e16401b4f6fc529c0c0244fc1b499c91316de82522f4
nas_copy_r2.sh f609a5d43fb550484a7df7232b4ed083fe555de28efca9dd2c047931191e3185
PLAN_S07_0P1M.txt 7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf
ALLOT_133_r1.txt 7aafac940861e44504f7c526ab8b3115930b7018ffff4063d961ee1af8a3fe8f
LIST
c=$(grep '^ZERO_N2_COMPLETE' zero_n2_01.log)
echo "$c" | grep -q '"all_windows_bitwise_equal": true' || { echo "NOISE_REFUSED step 1 did not pass"; exit 3; }
echo "$c" | grep -q '"controls_failed_as_required": true' || { echo "NOISE_REFUSED step 1 controls did not fail"; exit 3; }
echo "$c" | grep -q '"mode": "real"' || { echo "NOISE_REFUSED step 1 was not the real run"; exit 3; }
if pgrep -u thsxw -f "certificate_middle_20261210/[r]un_middle.py|certificate_tail_5109_5858_20261210/[s]egment.py|tools/[n]oise_driver_" > /dev/null; then
  echo "NOISE_REFUSED a seed-06 certificate process or a noise driver is alive"; exit 3; fi
if pgrep -u thsxw -f "[r]un_ledger_133|[p]redict_ledger_133" > /dev/null || [ -e noise/DENSE08_SEEN ]; then
  echo "NOISE_REFUSED a DenseTNT ledger process is alive or was seen"; exit 3; fi
done_lines=$(grep -c '^S06_MIDDLE_DONE' "$M/run.log" || true)
mv_present=0; [ -e "$Q/MIDDLE_VERIFIED.json" ] && mv_present=1
segs=0; segs_av=0
for s in "$Q"/w[0-9][0-9][0-9][0-9]-[0-9][0-9][0-9][0-9]; do [ -d "$s" ] || continue; segs=$((segs+1)); [ -e "$s/ARCHIVE_VERIFIED.json" ] && segs_av=$((segs_av+1)); done
inprog=$(find "$Q" -maxdepth 1 -name '*.inprogress' | wc -l)
echo "S06_MARKERS done_lines $done_lines middle_verified_present $mv_present segments $segs with_archive_verified $segs_av inprogress $inprog"
[ "$done_lines" -ge 1 ] && [ "$mv_present" -eq 1 ] && [ "$segs" -ge 1 ] && [ "$segs_av" -eq "$segs" ] && [ "$inprog" -eq 0 ] || { echo "NOISE_REFUSED seed-06 middle markers incomplete"; exit 3; }
test ! -e noise/driver.log
mkdir -p noise
[ -e noise/RESERVE.json ] || echo '{"components": {"densetnt_07_ledger": 29016860839, "mtr08_certificate_b": 55027705840}}' > noise/RESERVE.json
echo "RESERVE $(cat noise/RESERVE.json)"
mkdir -p "$NASP"
df -B1 --output=target,avail "$D" | tail -n 1 | sed 's/^/ROOT_AVAIL /'
NOISE_D="$D" NOISE_HOST=133 NOISE_ALLOT=tools/ALLOT_133_r1.txt PLAN_SHA=7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf \
  NAS_PARENT="$NASP" DENSE_CHECK=1 NOISE_ROOT=noise NOISE_MODE=real nohup setsid bash tools/noise_driver_r5.sh > noise/driver.log 2>&1 < /dev/null &
echo "NOISE_DRIVER_SUBMITTED $! allot ALLOT_133_r1"
sleep 45
grep -vE 'UserWarning|IntTensor' noise/driver.log | tail -n 8 | cut -c1-400
echo CL1017_07_NOISE_LAUNCH_END
PAYLOADEOF
test "$(sha256sum trig/trig133_noise_r1.sh | cut -d' ' -f1)" = f3553e11835817c3a305ae57038213963b9d4fe23c80d116d38d96a7fba99b75 || { echo "INSTALL_DIGEST_MISMATCH trig"; exit 3; }
test "$(sha256sum trig/noise_launch_133_r5.sh | cut -d' ' -f1)" = 02868601983c89aeb437a8afdd6a4d3d7a27263c84fa2bec8afdaddaf44e2d4f || { echo "INSTALL_DIGEST_MISMATCH launcher"; exit 3; }
[ -e tools/noise_launch_133_r5.sh ] || cp trig/noise_launch_133_r5.sh tools/noise_launch_133_r5.sh
test "$(sha256sum tools/noise_launch_133_r5.sh | cut -d' ' -f1)" = 02868601983c89aeb437a8afdd6a4d3d7a27263c84fa2bec8afdaddaf44e2d4f
echo "INSTALL_OK trig133_noise_r1.sh f3553e11 + tools/noise_launch_133_r5.sh 02868601"
cat > trig/install_job.sh <<'JOBEOF'
D=/var/tmp/thsxw_mtr_womd07_133_20261211
cd "$D"
echo "JOB_START $(date -Iseconds)"
B="$D/trig/rehearsal_t1"; mkdir -p "$B"
echo 'run_launcher() { echo "LAUNCHER_STUB_RAN $(date -Iseconds)" >> launcher_runs.txt; echo "stub launcher"; }' > "$B/stubs.sh"
mk() { skip=${2:-none}; mkdir -p "$B/$1/d/noise" "$B/$1/d/locks" "$B/$1/m" "$B/$1/q/w0000-0100" "$B/$1/q/w0100-0200"
  if [ "$skip" = nodone ]; then : > "$B/$1/m/run.log"; else echo "S06_MIDDLE_DONE stand-in" > "$B/$1/m/run.log"; fi
  [ "$skip" = nomv ] || echo '{}' > "$B/$1/q/MIDDLE_VERIFIED.json"
  echo '{}' > "$B/$1/q/w0000-0100/ARCHIVE_VERIFIED.json"; [ "$skip" = noav ] || echo '{}' > "$B/$1/q/w0100-0200/ARCHIVE_VERIFIED.json"; }
go() { c=$1; env TRIG_D="$B/$c/d" TRIG_M="$B/$c/m" TRIG_Q="$B/$c/q" TRIG_STUBS="$B/stubs.sh" TRIG_INTERVAL=1 TRIG_LIMIT_S=4 \
  TRIG_S06_PAT='[r]ehearsal_s06mid' TRIG_DENSE_PAT='[r]ehearsal_dnsx' bash trig/trig133_noise_r1.sh >> "$B/$c/trig.log" 2>&1; }
mk A; go A; go A
mk B; ( exec -a rehearsal_s06mid sleep 8 ) & go B
mk C nomv; go C
mk C2 noav; go C2
mk C3 nodone; go C3
mk C4; touch "$B/C4/q/w0200-0300.inprogress"; go C4
mk D; mkdir "$B/D/d/locks/noise_start"; go D
mk E; ( exec -a rehearsal_dnsx sleep 8 ) & go E
mk F; mkdir "$B/F/d/locks/certB_start"; go F
mk G; touch "$B/G/d/noise/DENSE08_SEEN"; go G
mk H; touch "$B/H/d/noise/HOLD_NEW_SEGMENTS"; go H
sleep 9
ok=1
check() { c=$1; want_runs=$2; want_lock=$3; key=$4
  runs=$(cat "$B/$c/d/launcher_runs.txt" 2>/dev/null | wc -l); lock=0; [ -d "$B/$c/d/locks/noise_start" ] && lock=1
  k=0; grep -q "$key" "$B/$c/trig.log" && k=1
  if [ "$runs" = "$want_runs" ] && [ "$lock" = "$want_lock" ] && [ "$k" = 1 ]; then r=PASS; else r=FAIL; ok=0; fi
  echo "CASE $c $r launcher_runs $runs (want $want_runs) lock $lock (want $want_lock) key '$key' found $k"; }
check A 1 1 "TRIG1_NOT_FIRED lock exists"
[ "$(grep -c TRIG1_FIRED "$B/A/trig.log")" = 1 ] || ok=0; echo "CASE A fired_lines $(grep -c TRIG1_FIRED "$B/A/trig.log")"
check B 0 0 "TRIG1_GAVE_UP"
check C 0 0 "TRIG1_GAVE_UP"
check C2 0 0 "TRIG1_GAVE_UP"
check C3 0 0 "TRIG1_GAVE_UP"
check C4 0 0 "TRIG1_GAVE_UP"
check D 0 1 "TRIG1_NOT_FIRED lock exists"
check E 0 0 "TRIG1_NOT_FIRED a DenseTNT ledger process is alive"
check F 0 0 "TRIG1_NOT_FIRED step 3 has begun"
check G 0 0 "TRIG1_NOT_FIRED DenseTNT seen marker"
check H 0 0 "TRIG1_NOT_FIRED hold file"
grep -h "TRIG1_GAVE_UP" "$B"/C*/trig.log | cut -c1-200
[ "$ok" = 1 ] || { echo "REHEARSAL_FAIL: no tmux started $(date -Iseconds)"; exit 0; }
echo "REHEARSAL_PASS $(date -Iseconds)"
tmux new-session -d -s cl1017_t133 -n trig1 "bash $D/trig/trig133_noise_r1.sh 2>&1 | tee -a $D/trig/noise.log"
sleep 3
tmux ls; tail -n 3 trig/noise.log | cut -c1-250
echo "JOB_DONE $(date -Iseconds)"
JOBEOF
nohup setsid bash trig/install_job.sh > trig/install_job.log 2>&1 < /dev/null &
echo "INSTALL_JOB_SUBMITTED $!"
echo CL1017_17_INSTALL133_END
