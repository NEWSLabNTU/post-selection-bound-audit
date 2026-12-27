set -u
# Supplement CL1017-22 section 2 (241 part withdrawn by CL1017-23): the 0.1 m noise of seed 06, then of seed 08, on 133
# and 139 after the seed-08 main line. One copy per host, inside tmux. Same plan, allotment, programs and receipts as the
# seed-07 noise (windows 0-3000 on 139, 3000-5858 on 133; driver r5 with the seed's program and hash seed).
# Order on this host:
#   1 wait until seed 08 no longer needs the card here: 133 = its run returned 0 (part B copied to the NAS); 139 = part A
#     done. Any other end of the seed-08 run: report, no noise.
#   2 per seed 06, 08: (08: wait for the 32 reference shards of its formal ledger) -> zero-amplitude check on the 32
#     windows against that seed's formal ledger, bit for bit -> only if all equal and both controls failed: the driver.
#   3 the driver ends early on a low card, low space or a DenseTNT ledger process (133): wait and call it again; verified
#     segments are skipped. A stop or hold file, a nonzero segment exit or a failed zero check ends the queue: report.
# Nothing is deleted, no other process is signalled, no labels, no scoring. NQ_* variables are for the rehearsal.
HOST=${1:?133 or 139}; H=$(cd "$(dirname "$0")" && pwd)
case "$HOST" in
  139) R8=${NQ_R8:-/var/tmp/thsxw_mtr_womd08_139_20261212}; BASE=${NQ_BASE:-/mnt/wd/thsxw}; DC=0; NASROOT= ;;
  133) R8=${NQ_R8:-/var/tmp/thsxw_mtr_womd08_133_20261212}; BASE=${NQ_BASE:-/var/tmp}; DC=1
       NASROOT=${NQ_NAS-/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205} ;;
  *) echo "bad host"; exit 3 ;;
esac
PLAN_SHA=7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf
POLL=${NQ_POLL:-60}; RETRY=${NQ_RETRY:-300}; LIMIT_S=${NQ_LIMIT_S:-345600}; VERIFY_S=${NQ_VERIFY_S:-7200}
DENSE_PAT='[r]un_ledger_133|[p]redict_ledger_133'
log() { echo "$(date -Iseconds) $*"; }
gpu_free() { nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' '; }
dense_alive() { [ "$DC" = 1 ] && pgrep -u "$(id -un)" -f "$DENSE_PAT" > /dev/null; }
run_zero() { # $1 seed, cwd = the seed's folder
  ( export PYTHONPATH="$PWD/shared/code/derived:$PWD/shared/repos/MetaDrive:$PWD/shared/repos/ScenarioNet:$PWD/tools"
    export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
    CUDA_VISIBLE_DEVICES="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)" runtime/bin/python -Bu "tools/zero_n2_s$1.py" real "$PWD" ZERO_N2_WINDOWS_32.json zero_n2_01 ); }
run_driver() { # $1 seed, $2 NAS parent
  NOISE_D="$PWD" NOISE_HOST=$HOST NOISE_ALLOT=tools/ALLOT.txt PLAN_SHA=$PLAN_SHA NAS_PARENT="$2" DENSE_CHECK=$DC NOISE_ROOT=noise \
    NOISE_MODE=real bash "tools/noise_driver_s$1.sh"; }
get_ref() { # seed 08 only, cwd = its folder: 0 ready, 1 not yet, 3 refused. 139 makes them from its own formal ledger after
  # the read-back; 133 pulls them from 139 with the owner's key and hashes them again.
  if [ "$HOST" = 139 ]; then [ -s "$R8/production/formal/READBACK.json" ] || return 1
    nice -n 10 runtime/bin/python -I -B tools/make_ref_s08.py make "$R8/production/formal" "$PWD" || return 3; return 0; fi
  S=/mnt/wd/thsxw/thsxw_mtr_womd08_139_noise_20261212
  K="-n -i /home/thsxw/.ssh/id_pull139 -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o StrictHostKeyChecking=yes -o UserKnownHostsFile=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/known_hosts_139"
  ssh $K thsxw@10.4.42.139 "test -s $S/REF_READY.json" || return 1
  [ -e ref_formal ] && return 3
  ssh $K thsxw@10.4.42.139 "tar -C $S -cf - ref_formal ZERO_N2_WINDOWS_32.json" | tar --no-same-owner -xf -
  [ "${PIPESTATUS[*]}" = "0 0" ] || return 3
  runtime/bin/python -I -B tools/make_ref_s08.py check "$PWD" || return 3; }
[ -n "${NQ_STUBS:-}" ] && . "$NQ_STUBS"
end=$(( $(date +%s) + LIMIT_S ))
late() { [ "$(date +%s)" -ge "$end" ]; }
log "NQ_START host $HOST r8 $R8 base $BASE pid $$"
i=0
while :; do
  if [ "$HOST" = 133 ]; then l=$(grep -h 'TRIG_S08_RUN_RETURNED ' "$R8/trig/s08.log" 2>/dev/null | tail -n 1); ok='RUN_RETURNED 0$'
  else x=$(cat "$R8/trig/s08.log" "$R8/gate_a/continue.log" 2>/dev/null | grep -E '^PART_END A |RUN_RETURNED [1-9]') # read once: the gate may append in between
    l=$(printf '%s\n' "$x" | tail -n 1); ok='^PART_END A done '; fi
  if [ -n "$l" ]; then
    echo "$l" | grep -qE "$ok" && { log "NQ_S08_CARD_DONE $l"; break; }
    # 139: part A stopped by the space gate is continued by that gate; keep waiting. Other ends: report.
    if [ "$HOST" = 139 ] && printf '%s\n' "$x" | grep '^PART_END A ' | tail -n 1 | grep -q '^PART_END A stopped ' \
       && ! grep -q GATE_A_REPORT "$R8/gate_a/gate.log" 2>/dev/null; then :; else log "NQ_STOP seed 08 ended otherwise: $l: report, no noise"; exit 0; fi
  fi
  late && { log "NQ_GAVE_UP seed 08 still has the card after $LIMIT_S s"; exit 0; }
  [ $((i % 60)) -eq 0 ] && log "NQ_WAIT seed 08 (${l:-running})"; i=$((i+1)); sleep "$POLL"
done
if [ "$HOST" = 139 ] && cd "$BASE/thsxw_mtr_womd08_139_noise_20261212" && [ ! -s REF_READY.json ]; then # early, so that 133 need not wait
  get_ref; r=$?; log "NQ_REF_EARLY seed 08 rc $r"; [ "$r" = 3 ] && { log "NQ_STOP seed 08 references refused: report"; exit 0; }; fi
card() { # waits for the card: free >= 12288 MiB and no DenseTNT ledger process
  i=0; while dense_alive || [ "$(gpu_free)" -lt 12288 ]; do
    late && { log "NQ_GAVE_UP card"; exit 0; }
    [ $((i % 12)) -eq 0 ] && log "NQ_WAIT card free_mib $(gpu_free) dense $(dense_alive && echo yes || echo no)"; i=$((i+1)); sleep "$RETRY"; done; }
for s in 06 08; do
  D=$BASE/thsxw_mtr_womd${s}_${HOST}_noise_20261212; cd "$D" || { log "NQ_STOP $D missing"; exit 0; }
  i=0; until [ -s REF_READY.json ]; do # 06: installed with the folder; 08: written by make_ref_s08 (139) or the pull (133)
    late && { log "NQ_GAVE_UP seed $s references"; exit 0; }
    if [ "$s" = 08 ]; then get_ref; r=$?; [ "$r" = 0 ] && { log "NQ_REF_READY seed 08"; break; }
      [ "$r" = 3 ] && { log "NQ_STOP seed 08 references refused: report"; exit 0; }; fi
    [ $((i % 30)) -eq 0 ] && log "NQ_WAIT references of seed $s"; i=$((i+1)); sleep "$RETRY"; done
  if ! grep -q '^ZERO_N2_COMPLETE' zero_n2_01.log 2>/dev/null; then
    [ -e zero_n2_01 ] || [ -e zero_n2_01.log ] && { log "NQ_STOP seed $s: zero output without its completion line: report"; exit 0; }
    card; log "NQ_ZERO_START seed $s free_mib $(gpu_free)"; run_zero "$s" > zero_n2_01.log 2>&1; log "NQ_ZERO_EXIT seed $s $?"
  fi
  c=$(grep '^ZERO_N2_COMPLETE' zero_n2_01.log); echo "$c" | cut -c1-600
  for want in '"all_windows_bitwise_equal": true' '"controls_failed_as_required": true' '"mode": "real"' '"windows": 32'; do
    echo "$c" | grep -q "$want" || { log "NQ_STOP seed $s: zero check lacks $want: no noise, report"; exit 0; }; done
  P=; [ -n "$NASROOT" ] && P=$NASROOT/s${s}_noise_0p1m_20261212/segments
  n=0
  while :; do
    left=$(for g in $(cat tools/ALLOT.txt); do [ -e "noise/$g/SEG_VERIFIED.json" ] || echo "$g"; done | tr '\n' ' ')
    [ -z "$left" ] && break
    late && { log "NQ_GAVE_UP seed $s left $left"; exit 0; }
    card; n=$((n+1)); L=noise/driver_$(printf %02d $n).log; [ -e "$L" ] && { log "NQ_STOP $L exists"; exit 0; }
    log "NQ_DRIVER_START seed $s call $n left $left"; run_driver "$s" "$P" > "$L" 2>&1
    why=$(grep -E '^NOISE_DRIVER_(HOLD|STOP_FILE|DENSE_SEEN|GPU_LOW|SPACE_LOW|REFUSED)|^NOISE_SEGMENT_EXIT .* rc [1-9]|^NOISE_SEGMENT_EXIT .* rc 1[0-9]' "$L" | tail -n 1)
    log "NQ_DRIVER_RETURNED seed $s call $n ${why:-allotment done}"
    case "$why" in
      "") t=0; while for g in $(cat tools/ALLOT.txt); do [ -e "noise/$g/SEG_VERIFIED.json" ] || { echo "$g"; break; }; done | grep -q .; do
            [ "$t" -ge "$VERIFY_S" ] && { log "NQ_STOP seed $s: a finished segment did not verify within $VERIFY_S s: report"; exit 0; }; sleep "$POLL"; t=$((t+POLL)); done ;;
      NOISE_DRIVER_DENSE_SEEN*) while dense_alive; do late && { log "NQ_GAVE_UP dense"; exit 0; }; sleep "$RETRY"; done
            mv noise/DENSE08_SEEN "noise/DENSE08_SEEN.over_$(date +%Y%m%dT%H%M%S)" 2>/dev/null ;;
      NOISE_DRIVER_GPU_LOW*) sleep "$RETRY" ;;
      NOISE_DRIVER_SPACE_LOW*) log "NQ_SPACE_LOW seed $s: next try in an hour"; sleep "${NQ_SPACE_S:-3600}" ;;
      *) log "NQ_STOP seed $s: $why: report"; exit 0 ;;
    esac
  done
  log "NQ_SEED_DONE $s"
done
log "NQ_DONE both seeds"
