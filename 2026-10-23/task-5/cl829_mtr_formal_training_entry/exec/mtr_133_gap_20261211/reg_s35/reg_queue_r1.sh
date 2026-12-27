set -u
# Supplement CL1017-35: the noise of seeds 06, 07, 08 with the registered arithmetic on 133 and 139, after the seed-08
# certificate part of this host and before the curves. One copy per host, inside tmux. Order (its section 3):
#   06 at 0.1 m, 08 at 0.1 m, 07 at 0.1 m again, N2 at 0.01 m of 07, 06, 08; then the waiting curve queue is released.
#   1 wait until the old float32 queue (noise_queue_r1.sh) has ended at its hold file: "NQ_STOP seed 06: NOISE_DRIVER_HOLD".
#     It ends there by itself once the card is free (its HOLD_NEW_SEGMENTS files stay for good). Any other end of it is
#     reported once and this queue waits for pkg/REG_GO (set by hand with the reason inside).
#   2 per seed, once: the zero-amplitude check on the 32 windows with the registered N2 construction (zero_reg.py), bit for bit
#     against that seed's formal ledger; only if all equal and both controls failed as required, the segments of the item.
#   3 the driver ends early on a low card, low space or a DenseTNT ledger process (133): wait, call again; verified segments
#     are skipped. A stop file, a nonzero exit, a refusal or a failed check ends this queue: report.
#   4 all items done: if this host has curve segments in any ALLOT.txt, write NOISE_0P1M_DONE for curve_queue_r1.sh.
# pkg/HOLD_REG pauses before the next zero check or driver call. Deletes nothing, signals nothing, no labels, no scoring.
HOST=${1:?133 or 139}; H=$(cd "$(dirname "$0")" && pwd)
case "$HOST" in
  139) BASE=${RQ_BASE:-/mnt/wd/thsxw}; DC=0; NASROOT= ;;
  133) BASE=${RQ_BASE:-/var/tmp}; DC=1; NASROOT=${RQ_NAS-/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205} ;;
  *) echo "bad host"; exit 3 ;;
esac
NQLOG=${RQ_NQLOG:-$BASE/thsxw_mtr_womd0608_noise_pkg_20261212/queue.log}; CPKG=${RQ_CPKG:-$BASE/thsxw_mtr_womd_curves_pkg_20261212}
PLAN_SHA=7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf; AMPS_SHA=8a9d627c7e045b2ccd715760c5e8fd2eadecc5e0e4fe97fc099d3d9d79ca0a96
POLL=${RQ_POLL:-60}; RETRY=${RQ_RETRY:-300}; LIMIT_S=${RQ_LIMIT_S:-1209600}; VERIFY_S=${RQ_VERIFY_S:-7200}
DENSE_PAT='[r]un_ledger_133|[p]redict_ledger_133'
ITEMS="06:reg_0p1m 08:reg_0p1m 07:reg_0p1m 07:reg_n2_0p01m 06:reg_n2_0p01m 08:reg_n2_0p01m"
log() { echo "$(date -Iseconds) $*"; }
gpu_free() { nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' '; }
dense_alive() { [ "$DC" = 1 ] && pgrep -u "$(id -un)" -f "$DENSE_PAT" > /dev/null; }
run_zero() { # $1 seed, cwd = the seed's folder
  ( export PYTHONPATH="$PWD/shared/code/derived:$PWD/shared/repos/MetaDrive:$PWD/shared/repos/ScenarioNet:$PWD/tools" CURVE_SEED=$1
    export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
    CUDA_VISIBLE_DEVICES="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)" runtime/bin/python -Bu tools/zero_reg.py real "$PWD" ZERO_N2_WINDOWS_32.json zero_reg_01 ); }
run_driver() { # $1 seed, $2 set folder name, $3 NAS parent
  NOISE_D="$PWD" NOISE_HOST=$HOST CURVE_SEED=$1 CURVE_AMP=$2 NOISE_ALLOT=tools/ALLOT_$2.txt PLAN_SHA=$PLAN_SHA AMPS_SHA=$AMPS_SHA NAS_PARENT="$3" DENSE_CHECK=$DC \
    NOISE_MODE=real bash tools/noise_reg_driver.sh; }
[ -n "${RQ_STUBS:-}" ] && . "$RQ_STUBS"
end=$(( $(date +%s) + LIMIT_S ))
late() { [ "$(date +%s)" -ge "$end" ]; }
hold() { i=0; while [ -e "$H/HOLD_REG" ] || [ -e "$BASE/HOLD_REG" ]; do late && { log "RQ_GAVE_UP hold"; exit 0; }; [ $((i % 60)) -eq 0 ] && log "RQ_HOLD paused by HOLD_REG"; i=$((i+1)); sleep "$POLL"; done; }
card() { i=0; while dense_alive || [ "$(gpu_free)" -lt 12288 ]; do late && { log "RQ_GAVE_UP card"; exit 0; }
  [ $((i % 12)) -eq 0 ] && log "RQ_WAIT card free_mib $(gpu_free) dense $(dense_alive && echo yes || echo no)"; i=$((i+1)); sleep "$RETRY"; done; hold; }
log "RQ_START host $HOST base $BASE pid $$"
i=0; told=
while :; do
  q=$(grep -E ' NQ_(DONE|STOP|GAVE_UP)' "$NQLOG" 2>/dev/null | tail -n 1)
  [ -s "$H/REG_GO" ] && { q="by hand: $(head -n 1 "$H/REG_GO")"; break; }
  case "$q" in *" NQ_STOP seed 06: NOISE_DRIVER_HOLD "*) break ;; "") ;;
    *) [ "$told" = "$q" ] || { log "RQ_REPORT the old queue ended otherwise ($q): waiting for REG_GO"; told=$q; } ;; esac
  late && { log "RQ_GAVE_UP waiting for the old queue"; exit 0; }
  [ $((i % 120)) -eq 0 ] && log "RQ_WAIT the old queue still waits for seed 08 (${q:-running})"; i=$((i+1)); sleep "$POLL"
done
log "RQ_TURN $q"
unverified() { for g in $(cat "tools/ALLOT_$1.txt"); do [ -e "$1/$g/SEG_VERIFIED.json" ] || echo "$g"; done | tr '\n' ' '; }
for item in $ITEMS; do
  s=${item%%:*}; a=${item#*:}
  D=$BASE/thsxw_mtr_womd${s}_${HOST}_curves_20261212; cd "$D" || { log "RQ_STOP $D missing: report"; exit 0; }
  [ -f "tools/ALLOT_$a.txt" ] && [ -s REF_READY.json ] || { log "RQ_STOP seed $s $a: allotment or references missing: report"; exit 0; }
  [ -z "$(unverified "$a")" ] && { log "RQ_ITEM_DONE seed $s $a (nothing left on this host)"; continue; }
  if ! grep -q '^ZERO_REG_CODE' zero_reg_01.log 2>/dev/null; then
    [ -e zero_reg_01 ] || [ -e zero_reg_01.log ] && { log "RQ_STOP seed $s: zero output without its completion line: report"; exit 0; }
    card; log "RQ_ZERO_START seed $s free_mib $(gpu_free)"; run_zero "$s" > zero_reg_01.log 2>&1; log "RQ_ZERO_EXIT seed $s $?"
    grep '^ZERO_N2_COMPLETE' zero_reg_01.log | cut -c1-600
  fi
  c=$(grep '^ZERO_N2_COMPLETE' zero_reg_01.log); grep -q '^ZERO_REG_CODE' zero_reg_01.log || c=
  for want in '"all_windows_bitwise_equal": true' '"controls_failed_as_required": true' '"mode": "real"' '"windows": 32'; do
    echo "$c" | grep -q "$want" || { log "RQ_STOP seed $s: zero check lacks $want: no noise, report"; exit 0; }; done
  P=; [ -n "$NASROOT" ] && P=$NASROOT/s${s}_noise_reg_20261212/$a
  n=0; mkdir -p logs
  while :; do
    left=$(unverified "$a"); [ -z "$left" ] && break
    late && { log "RQ_GAVE_UP seed $s $a left $left"; exit 0; }
    card; n=$((n+1)); L=logs/driver_${a}_$(printf %02d $n).log; while [ -e "$L" ]; do n=$((n+1)); L=logs/driver_${a}_$(printf %02d $n).log; done
    log "RQ_DRIVER_START seed $s $a call $n left $left"; run_driver "$s" "$a" "$P" > "$L" 2>&1
    why=$(grep -E '^NOISE_DRIVER_(HOLD|STOP_FILE|DENSE_SEEN|GPU_LOW|SPACE_LOW|REFUSED)|^NOISE_SEGMENT_EXIT .* rc [1-9]' "$L" | tail -n 1)
    log "RQ_DRIVER_RETURNED seed $s $a call $n ${why:-allotment done}"
    case "$why" in
      "") t=0; while [ -n "$(unverified "$a")" ]; do
            [ "$t" -ge "$VERIFY_S" ] && { log "RQ_STOP seed $s $a: a finished segment did not verify within $VERIFY_S s: report"; exit 0; }; sleep "$POLL"; t=$((t+POLL)); done ;;
      NOISE_DRIVER_DENSE_SEEN*) while dense_alive; do late && { log "RQ_GAVE_UP dense"; exit 0; }; sleep "$RETRY"; done ;;
      NOISE_DRIVER_GPU_LOW*) sleep "$RETRY" ;;
      NOISE_DRIVER_SPACE_LOW*) log "RQ_SPACE_LOW seed $s $a: next try in an hour"; sleep "${RQ_SPACE_S:-3600}" ;;
      *) log "RQ_STOP seed $s $a: $why: report"; exit 0 ;;
    esac
  done
  log "RQ_ITEM_DONE seed $s $a"
done
if cat "$BASE"/thsxw_mtr_womd0[678]_"${HOST}"_curves_20261212/tools/ALLOT.txt | grep -q .; then
  echo "CL1017-35 items 1-4 of section 3 done on $HOST $(date -Iseconds)" > "$CPKG/NOISE_0P1M_DONE"; log "RQ_CURVES_RELEASED $CPKG/NOISE_0P1M_DONE"
else log "RQ_NO_CURVES no curve segment is allotted to this host; its curve queue keeps waiting"; fi
log "RQ_DONE all six items"
