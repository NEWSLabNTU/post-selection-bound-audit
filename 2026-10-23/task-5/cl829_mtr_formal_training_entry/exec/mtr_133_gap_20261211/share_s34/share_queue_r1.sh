set -u
# CL1020-34 section B: the noise and curve work of 133 and 139 after the seed-08 certificate part, without gaps on the card.
# Replaces reg_queue_r1.sh and curve_queue_r1.sh, which stay parked (HOLD_REG, HOLD_CURVES). One copy per host, inside tmux.
#   1 start when the certificate part of this host is computed: "PART_END B done" (133) / "PART_END A done" (139). What follows
#     it (copy, merge, read-back) needs no card. Any other end of that run: report once, wait for pkg/SHARE_GO (set by hand).
#   2 own segments (tools/ALLOT_<set>.txt): 0.1 m of 06, 08, 07, then N2 0.01 m of 07, 06.
#   3 shared segments: N2 0.01 m of 08, then the curves 07, 06, 08. Both hosts claim one at a time from the same table
#     (claim_r1.sh on 139). 139 writes on its disk; 133 writes to the NAS (noise_share_driver.sh). On 139 a curve is claimed only
#     after the read-back of the seed-08 certificate (our own main line first).
# Card gate: two readings GAP s apart with >= 12288 MiB free and, on 133, no DenseTNT ledger process; else again after RETRY s.
# Nothing here looks at other users' processes. Per seed the zero-amplitude check on the 32 windows comes first (noise: zero_reg.py,
# curves: the seed's program); a difference stops the queue. The next segment starts while the previous one is being checked; a
# failed check stops the queue before the next segment. A file error on the NAS is tried again, 5 times per segment. If writing
# holds the card up (write_wait_s + write_drain_s above 5 % of the loop), 133 claims nothing more: report.
# pkg/HOLD_SHARE pauses before the next segment. Deletes nothing, signals nothing, no labels, no scoring. SQ_* = rehearsal.
HOST=${1:?133 or 139}; H=$(cd "$(dirname "$0")" && pwd)
case "$HOST" in
  139) BASE=${SQ_BASE:-/mnt/wd/thsxw}; DC=0; NASROOT=; R8=${SQ_R8:-/var/tmp/thsxw_mtr_womd08_139_20261212} ;;
  133) BASE=${SQ_BASE:-/var/tmp}; DC=1; NASROOT=${SQ_NAS-/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205}; R8=${SQ_R8:-/var/tmp/thsxw_mtr_womd08_133_20261212} ;;
  *) echo "bad host"; exit 3 ;;
esac
export PLAN_SHA=7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf
CURVE_SHA=bd48841dc7649fd75863013a72f943d70763f4634c05debd400f08d71d492a92; SETS_SHA=8a9d627c7e045b2ccd715760c5e8fd2eadecc5e0e4fe97fc099d3d9d79ca0a96
TABLE_SHA=${SQ_TABLE_SHA:-d9d693d3355884687853fe93e99e97393449fe08e02480bbf30c5be2875a7af9}
POLL=${SQ_POLL:-10}; RETRY=${SQ_RETRY:-60}; GAP=${SQ_GAP:-5}; LIMIT_S=${SQ_LIMIT_S:-1209600}; VERIFY_S=${SQ_VERIFY_S:-14400}; EVERY=${SQ_EVERY:-3600}
DENSE_PAT='[r]un_ledger_133|[p]redict_ledger_133'; OWN="06:reg_0p1m 08:reg_0p1m 07:reg_0p1m 07:reg_n2_0p01m 06:reg_n2_0p01m"; ST=$H/state; mkdir -p "$ST" "$H/one"
log() { echo "$(date -Iseconds) $*"; }
gpu_free() { nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' '; }
dense_alive() { [ "$DC" = 1 ] && pgrep -u "$(id -un)" -f "$DENSE_PAT" > /dev/null; }
folder() { echo "$BASE/thsxw_mtr_womd$1_${HOST}_curves_20261212"; }
run_zero() { # $1 seed, $2 program, $3 output; cwd = the seed's folder
  ( export PYTHONPATH="$PWD/shared/code/derived:$PWD/shared/repos/MetaDrive:$PWD/shared/repos/ScenarioNet:$PWD/tools" CURVE_SEED=$1
    export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
    CUDA_VISIBLE_DEVICES="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)" runtime/bin/python -Bu "tools/$2" real "$PWD" ZERO_N2_WINDOWS_32.json "$3" ); }
run_local() { # $1 seed, $2 set, $3 one-line allotment, $4 NAS parent or empty: the installed drivers, one segment
  local d t; case "$2" in amp*) d=noise_curve_driver.sh; t=$CURVE_SHA ;; *) d=noise_reg_driver.sh; t=$SETS_SHA ;; esac
  NOISE_D="$PWD" NOISE_HOST=$HOST CURVE_SEED=$1 CURVE_AMP=$2 NOISE_ALLOT=$3 AMPS_SHA=$t NAS_PARENT="$4" DENSE_CHECK=$DC NOISE_MODE=real bash "tools/$d"; }
run_share() { # $1 seed, $2 set, $3 segment, $4 NAS folder, $5 local ledgers
  NOISE_D="$PWD" NOISE_HOST=$HOST CURVE_SEED=$1 CURVE_AMP=$2 SHARE_SEG=$3 SHARE_OUT=$4 SHARE_LEDGERS=$5 CURVE_SHA=$CURVE_SHA SETS_SHA=$SETS_SHA DENSE_CHECK=$DC NOISE_MODE=real \
    bash "$H/noise_share_driver.sh"; }
claim() { # $1 token, $2 filter
  local c
  c="bash ${SQ_CLAIM_DIR:-/mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212}/claim_r1.sh $1 $HOST $2 $TABLE_SHA"
  [ "$HOST" = 139 ] && { $c; return; }
  timeout 90 ssh -n -i /home/thsxw/.ssh/id_pull139 -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o StrictHostKeyChecking=yes -o ServerAliveInterval=15 \
    -o ServerAliveCountMax=3 -o UserKnownHostsFile=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/known_hosts_139 thsxw@10.4.42.139 "$c"; }
[ -n "${SQ_STUBS:-}" ] && . "$SQ_STUBS"
end=$(( $(date +%s) + LIMIT_S ))
stop() { log "SQ_STOP $*: report"; exit 0; }
alive() { [ "$(date +%s)" -lt "$end" ] || { log "SQ_GAVE_UP $*"; exit 0; }; }
declare -A SAID=(); every() { local k=${1%% *} now; now=$(date +%s); [ $((now - ${SAID[$k]:-0})) -ge "$EVERY" ] && { SAID[$k]=$now; log "$*"; }; return 0; } # per kind of line at most one in EVERY s
L=/dev/null; wait_n=0
ready() { ! dense_alive && [ "$(gpu_free)" -ge 12288 ]; }
card() { while :; do alive card
  if [ -e "$H/HOLD_SHARE" ] || [ -e "$BASE/HOLD_SHARE" ]; then every "SQ_HOLD paused by HOLD_SHARE"; sleep "$POLL"; continue; fi
  ready && sleep "$GAP" && ready && return 0
  every "SQ_WAIT card free_mib $(gpu_free) dense $(dense_alive && echo yes || echo no)"; sleep "$RETRY"; done; }
checks() { local f l v # segments whose check is running: $ST/<row>.computed holds "<check log> <file that appears when it passed>"
  wait_n=0; for f in "$ST"/*.computed; do [ -e "$f" ] || continue; read -r l v < "$f"; [ -e "$v" ] && continue
    grep -q 'SEG_VERIFY_FAILED\|Traceback' "$l" 2>/dev/null && stop "the check of $(basename "$f" .computed) failed: $(tail -n 1 "$l" | cut -c1-300)"; wait_n=$((wait_n+1)); done; }
zero() { # $1 seed, $2 set; cwd = the seed's folder
  local p o e c want
  case "$2" in reg_*) p=zero_reg.py; o=zero_reg_01; e='^ZERO_REG_CODE' ;; *) o=zero_curve_01; e='^ZERO_N2_COMPLETE'; [ "$1" = 07 ] && p=zero_n2_s07_133.py || p=zero_n2_s$1.py ;; esac
  if ! grep -q "$e" $o.log 2>/dev/null; then
    [ -e $o ] || [ -e $o.log ] && stop "seed $1: $o without its completion line"
    card; log "SQ_ZERO_START seed $1 $p free_mib $(gpu_free)"; run_zero "$1" "$p" "$o" > $o.log 2>&1; log "SQ_ZERO_EXIT seed $1 $p $?"
    grep '^ZERO_N2_COMPLETE' $o.log | cut -c1-600; fi
  c=$(grep '^ZERO_N2_COMPLETE' $o.log); grep -q "$e" $o.log || c=
  for want in '"all_windows_bitwise_equal": true' '"controls_failed_as_required": true' '"mode": "real"' '"windows": 32'; do
    echo "$c" | grep -q "$want" || stop "seed $1: zero check $o lacks $want"; done; }
segment() { # $1 seed, $2 set, $3 segment, $4 own or shared; returns when it is computed
  local s a g w D N V n bad why
  s=$1; a=$2; g=$3; w=$4; row=${s}__${a}__${g}; [ -e "$ST/$row.computed" ] && return 0
  D=$(folder "$s"); cd "$D" || stop "$D missing"; [ -s REF_READY.json ] || stop "seed $s references missing"
  [ -e "$a/$g/SEG_VERIFIED.json" ] && { echo "$a/$g.finish.log $D/$a/$g/SEG_VERIFIED.json" > "$ST/$row.computed"; return 0; }
  zero "$s" "$a"; n=0; bad=0; mkdir -p logs; echo "$g" > "$H/one/$row.txt"
  case "$a" in amp*) N=$NASROOT/s${s}_noise_curves_20261212/$a ;; *) N=$NASROOT/s${s}_noise_reg_20261212/$a ;; esac
  while :; do
    card; checks; n=$((n+1)); L=$D/logs/sq_${a}_${g}_$(printf %02d $n).log; while [ -e "$L" ]; do n=$((n+1)); L=$D/logs/sq_${a}_${g}_$(printf %02d $n).log; done
    log "SQ_SEGMENT_START $w $s $a $g call $n checks_running $wait_n"
    if [ "$w" = shared ] && [ "$HOST" = 133 ]; then run_share "$s" "$a" "$g" "$N" "$H/ledgers/$row" > "$L" 2>&1; V="$H/ledgers/$row/finish.log $N/$g/SEG_VERIFIED.json"
    else run_local "$s" "$a" "$H/one/$row.txt" "${NASROOT:+$N}" > "$L" 2>&1; V="$D/$a/$g.finish.log $D/$a/$g/SEG_VERIFIED.json"; fi
    why=$(grep -E '^NOISE_DRIVER_(HOLD|STOP_FILE|DENSE_SEEN|GPU_LOW|SPACE_LOW|NAS_DOWN|REFUSED)|^NOISE_SEGMENT_EXIT .* rc [1-9]' "$L" | tail -n 1)
    case "$why" in
      "") grep -q "^VERIFY_SUBMITTED $g " "$L" || stop "$row: the driver ended without a computed segment ($L)"
          echo "$V" > "$ST/$row.computed"; log "SQ_COMPUTED $w $s $a $g $(grep '^NOISE_END' "$L" | grep -oE '"(loop_seconds|rows_per_s|write_wait_s|write_drain_s)": [0-9.e-]+' | tr -d '"' | tr '\n' ' ')"; return 0 ;;
      NOISE_DRIVER_DENSE_SEEN*|NOISE_DRIVER_GPU_LOW*) log "SQ_AGAIN $row: $why" ;;
      NOISE_DRIVER_SPACE_LOW*) every "SQ_SPACE_LOW $row: $why"; sleep "$RETRY" ;;
      NOISE_DRIVER_NAS_DOWN*) every "SQ_NAS_DOWN $row: $why"; sleep "$RETRY" ;;
      "NOISE_SEGMENT_EXIT $g rc 5 "*) bad=$((bad+1)); log "SQ_FILE_ERROR $row $bad: $(grep '^NOISE_FILE_ERROR' "$L" | cut -c1-200)"; [ $bad -ge 5 ] && stop "$row: 5 file errors"; sleep "$RETRY" ;;
      *) stop "$row: $why" ;;
    esac
    alive "$row"; done; }
log "SQ_START host $HOST base $BASE r8 $R8 pid $$"; told=
while :; do alive "the certificate part"
  [ -s "$H/SHARE_GO" ] && { q="by hand: $(head -n 1 "$H/SHARE_GO")"; break; }
  x=$(cat "$R8/trig/s08.log" "$R8/gate_a/continue.log" 2>/dev/null | grep -E "^PART_END [AB] |RUN_RETURNED ") # read once
  if [ "$HOST" = 133 ]; then q=$(printf '%s\n' "$x" | grep -E '^PART_END B done |RUN_RETURNED 0$' | tail -n 1); other=$(printf '%s\n' "$x" | grep -E 'RUN_RETURNED [1-9]' | tail -n 1)
  else q=$(printf '%s\n' "$x" | grep '^PART_END A ' | tail -n 1 | grep '^PART_END A done '); other=$(printf '%s\n' "$x" | grep -E 'RUN_RETURNED [1-9]' | tail -n 1)
    [ -n "$other" ] && printf '%s\n' "$x" | grep '^PART_END A ' | tail -n 1 | grep -q '^PART_END A stopped ' && ! grep -q GATE_A_REPORT "$R8/gate_a/gate.log" 2>/dev/null && other=; fi # the space gate continues it
  [ -n "$q" ] && break
  [ -n "$other" ] && [ "$told" != "$other" ] && { log "SQ_REPORT the certificate part ended otherwise ($other): waiting for SHARE_GO"; told=$other; }
  every "SQ_WAIT the seed-08 certificate part (${other:-running})"; sleep "$POLL"; done
log "SQ_TURN $q"
for item in $OWN; do s=${item%%:*}; a=${item#*:}; f=$(folder "$s")/tools/ALLOT_$a.txt; [ -f "$f" ] || stop "$f missing"
  for g in $(cat "$f"); do segment "$s" "$a" "$g" own; done; log "SQ_ITEM_COMPUTED $s $a"; done
log "SQ_OWN_COMPUTED"
for f in "$ST"/claim_*; do [ -e "$f" ] && segment $(cat "$f") shared; done # claimed before a restart
k=$(( $(ls "$ST" | grep -c '^claim_') + 1 ))
while :; do alive claims; checks; card
  f=all; [ "$HOST" = 139 ] && [ ! -s "$R8/production/certificate/READBACK.json" ] && f=n2
  r=$(claim "$HOST-$k" $f 2>/dev/null | grep -E '^(CLAIMED|NONE_LEFT|CLAIM_)' | head -n 1)
  case "$r" in
    "CLAIMED "*) echo "${r#CLAIMED }" > "$ST/claim_$(printf %03d $k)"; log "SQ_CLAIMED $k ${r#CLAIMED }"; k=$((k+1)); segment ${r#CLAIMED } shared
      if [ "$HOST" = 133 ] && grep '^NOISE_END' "$L" | sed 's/[",:{}]/ /g' | awk '{for(i=1;i<NF;i++)v[$i]=$(i+1)} END{exit !(v["write_wait_s"]+v["write_drain_s"] > 0.05*v["loop_seconds"])}'; then
        log "SQ_NAS_SLOW writing held the card up in $row: no further claim on this host: report"; break; fi ;;
    "NONE_LEFT all") log "SQ_NONE_LEFT"; break ;;
    "NONE_LEFT n2") every "SQ_WAIT the read-back of the seed-08 certificate before the first curve"; sleep "$POLL" ;;
    "CLAIM_REFUSED"*) stop "$r" ;;
    *) every "SQ_CLAIM_AGAIN no answer from the claim table (${r:-none})"; sleep "$RETRY" ;;
  esac; done
t=0; checks; while [ $wait_n -gt 0 ]; do [ $t -ge "$VERIFY_S" ] && stop "$wait_n computed segments did not verify within $VERIFY_S s"; sleep "$POLL"; t=$((t+POLL)); checks; done
log "SQ_DONE computed and checked on this host: $(ls "$ST" | grep -c '\.computed$') segments, claimed $((k-1))"
