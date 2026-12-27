set -u
# Supplement CL1017-28: the larger-amplitude curves (N1, N1b at 0.3, 1.0, 3.0 m) of seed 07, then 06, then 08, on 133 and 139,
# after the 0.1 m noise queue (noise_queue_r1.sh, left untouched) has finished seed 08. One copy per host, inside tmux.
#   1 wait for that queue's last line "NQ_DONE both seeds" (or pkg/NOISE_0P1M_DONE set by hand with the reason inside). If that
#     queue stopped, keep waiting: it is repaired first. On 139 also wait for the read-back of the seed-08 certificate.
#   2 per seed: zero-amplitude check on the 32 windows against that seed's formal ledger, bit for bit; only if all equal and
#     both controls failed as required: the three amplitudes in order, each with the segments of tools/ALLOT.txt.
#   3 the driver ends early on a low card, low space or a DenseTNT ledger process (133): wait, call again; verified segments
#     are skipped. A stop file, a nonzero exit, a refused amplitude or a failed check ends this queue: report.
# pkg/HOLD_CURVES pauses before the next zero check or driver call. Deletes nothing, signals nothing, no labels, no scoring.
HOST=${1:?133 or 139}; H=$(cd "$(dirname "$0")" && pwd)
case "$HOST" in
  139) BASE=${CQ_BASE:-/mnt/wd/thsxw}; DC=0; NASROOT=; R8=${CQ_R8:-/var/tmp/thsxw_mtr_womd08_139_20261212} ;;
  133) BASE=${CQ_BASE:-/var/tmp}; DC=1; NASROOT=${CQ_NAS-/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205}; R8= ;;
  *) echo "bad host"; exit 3 ;;
esac
NQLOG=${CQ_NQLOG:-$BASE/thsxw_mtr_womd0608_noise_pkg_20261212/queue.log}
PLAN_SHA=7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf; AMPS_SHA=bd48841dc7649fd75863013a72f943d70763f4634c05debd400f08d71d492a92
POLL=${CQ_POLL:-60}; RETRY=${CQ_RETRY:-300}; LIMIT_S=${CQ_LIMIT_S:-1209600}; VERIFY_S=${CQ_VERIFY_S:-7200}
DENSE_PAT='[r]un_ledger_133|[p]redict_ledger_133'
log() { echo "$(date -Iseconds) $*"; }
gpu_free() { nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' '; }
dense_alive() { [ "$DC" = 1 ] && pgrep -u "$(id -un)" -f "$DENSE_PAT" > /dev/null; }
zmod() { [ "$1" = 07 ] && echo zero_n2_s07_133 || echo "zero_n2_s$1"; }
run_zero() { # $1 seed, cwd = the seed's folder
  ( export PYTHONPATH="$PWD/shared/code/derived:$PWD/shared/repos/MetaDrive:$PWD/shared/repos/ScenarioNet:$PWD/tools"
    export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
    CUDA_VISIBLE_DEVICES="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)" runtime/bin/python -Bu "tools/$(zmod "$1").py" real "$PWD" ZERO_N2_WINDOWS_32.json zero_curve_01 ); }
run_driver() { # $1 seed, $2 amplitude name, $3 NAS parent
  NOISE_D="$PWD" NOISE_HOST=$HOST CURVE_SEED=$1 CURVE_AMP=$2 NOISE_ALLOT=tools/ALLOT.txt PLAN_SHA=$PLAN_SHA AMPS_SHA=$AMPS_SHA NAS_PARENT="$3" DENSE_CHECK=$DC \
    NOISE_MODE=real bash tools/noise_curve_driver.sh; }
get_ref() { # cwd = the curve folder of seed 08: its 32 reference shards, from the 0.1 m folder, hashed again. 0 ready, 1 not yet, 3 refused
  S=$BASE/thsxw_mtr_womd08_${HOST}_noise_20261212; [ -s "$S/REF_READY.json" ] || return 1
  [ -e ref_formal ] && return 3
  cp -r "$S/ref_formal" ref_formal && cp "$S/ZERO_N2_WINDOWS_32.json" . || return 3
  runtime/bin/python -I -B tools/make_ref_s08.py check "$PWD" || return 3; }
[ -n "${CQ_STUBS:-}" ] && . "$CQ_STUBS"
end=$(( $(date +%s) + LIMIT_S ))
late() { [ "$(date +%s)" -ge "$end" ]; }
hold() { i=0; while [ -e "$H/HOLD_CURVES" ] || [ -e "$BASE/HOLD_CURVES" ]; do late && { log "CQ_GAVE_UP hold"; exit 0; }; [ $((i % 60)) -eq 0 ] && log "CQ_HOLD paused by HOLD_CURVES"; i=$((i+1)); sleep "$POLL"; done; }
log "CQ_START host $HOST base $BASE pid $$"
i=0
while :; do
  q=$(grep -E ' NQ_(DONE|STOP|GAVE_UP)' "$NQLOG" 2>/dev/null | tail -n 1); w=
  case "$q" in *" NQ_DONE both seeds"*) ;; *) [ -s "$H/NOISE_0P1M_DONE" ] || w="the 0.1 m noise (${q:-not finished})" ;; esac
  [ -n "$w" ] || [ "$HOST" = 133 ] || [ -s "$R8/production/certificate/READBACK.json" ] || w="the read-back of the seed-08 certificate"
  [ -z "$w" ] && break
  late && { log "CQ_GAVE_UP waiting for $w"; exit 0; }
  [ $((i % 120)) -eq 0 ] && log "CQ_WAIT $w"; i=$((i+1)); sleep "$POLL"
done
log "CQ_TURN ${q:-by hand}"
card() { i=0; while dense_alive || [ "$(gpu_free)" -lt 12288 ]; do late && { log "CQ_GAVE_UP card"; exit 0; }
  [ $((i % 12)) -eq 0 ] && log "CQ_WAIT card free_mib $(gpu_free) dense $(dense_alive && echo yes || echo no)"; i=$((i+1)); sleep "$RETRY"; done; hold; }
unverified() { for g in $(cat tools/ALLOT.txt); do [ -e "$1/$g/SEG_VERIFIED.json" ] || echo "$g"; done | tr '\n' ' '; }
for s in 07 06 08; do
  D=$BASE/thsxw_mtr_womd${s}_${HOST}_curves_20261212; cd "$D" || { log "CQ_STOP $D missing: report"; exit 0; }
  i=0; until [ -s REF_READY.json ]; do # 07 and 06: installed with the folder
    late && { log "CQ_GAVE_UP references of seed $s"; exit 0; }
    if [ "$s" = 08 ]; then get_ref; r=$?; [ "$r" = 0 ] && { log "CQ_REF_READY seed 08"; break; }
      [ "$r" = 3 ] && { log "CQ_STOP seed 08 references refused: report"; exit 0; }; fi
    [ $((i % 30)) -eq 0 ] && log "CQ_WAIT references of seed $s"; i=$((i+1)); sleep "$RETRY"; done
  if ! grep -q '^ZERO_N2_COMPLETE' zero_curve_01.log 2>/dev/null; then
    [ -e zero_curve_01 ] || [ -e zero_curve_01.log ] && { log "CQ_STOP seed $s: zero output without its completion line: report"; exit 0; }
    card; log "CQ_ZERO_START seed $s free_mib $(gpu_free)"; run_zero "$s" > zero_curve_01.log 2>&1; log "CQ_ZERO_EXIT seed $s $?"
  fi
  c=$(grep '^ZERO_N2_COMPLETE' zero_curve_01.log); echo "$c" | cut -c1-600
  for want in '"all_windows_bitwise_equal": true' '"controls_failed_as_required": true' '"mode": "real"' '"windows": 32'; do
    echo "$c" | grep -q "$want" || { log "CQ_STOP seed $s: zero check lacks $want: no curve, report"; exit 0; }; done
  for a in amp1_0p3m amp2_1p0m amp3_3p0m; do
    P=; [ -n "$NASROOT" ] && P=$NASROOT/s${s}_noise_curves_20261212/$a
    n=0; mkdir -p logs
    while :; do
      left=$(unverified "$a"); [ -z "$left" ] && break
      late && { log "CQ_GAVE_UP seed $s $a left $left"; exit 0; }
      card; n=$((n+1)); L=logs/driver_${a}_$(printf %02d $n).log; while [ -e "$L" ]; do n=$((n+1)); L=logs/driver_${a}_$(printf %02d $n).log; done
      log "CQ_DRIVER_START seed $s $a call $n left $left"; run_driver "$s" "$a" "$P" > "$L" 2>&1
      why=$(grep -E '^NOISE_DRIVER_(HOLD|STOP_FILE|DENSE_SEEN|GPU_LOW|SPACE_LOW|REFUSED)|^NOISE_SEGMENT_EXIT .* rc [1-9]' "$L" | tail -n 1)
      log "CQ_DRIVER_RETURNED seed $s $a call $n ${why:-allotment done}"
      case "$why" in
        "") t=0; while [ -n "$(unverified "$a")" ]; do
              [ "$t" -ge "$VERIFY_S" ] && { log "CQ_STOP seed $s $a: a finished segment did not verify within $VERIFY_S s: report"; exit 0; }; sleep "$POLL"; t=$((t+POLL)); done ;;
        NOISE_DRIVER_DENSE_SEEN*) while dense_alive; do late && { log "CQ_GAVE_UP dense"; exit 0; }; sleep "$RETRY"; done ;;
        NOISE_DRIVER_GPU_LOW*) sleep "$RETRY" ;;
        NOISE_DRIVER_SPACE_LOW*) log "CQ_SPACE_LOW seed $s $a: next try in an hour"; sleep "${CQ_SPACE_S:-3600}" ;;
        *) log "CQ_STOP seed $s $a: $why: report"; exit 0 ;;
      esac
    done
    log "CQ_AMPLITUDE_DONE seed $s $a"
  done
  log "CQ_SEED_DONE $s"
done
log "CQ_DONE all three seeds"
