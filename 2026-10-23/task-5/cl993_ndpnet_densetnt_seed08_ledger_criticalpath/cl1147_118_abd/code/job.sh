# CL1147 on 118: one lane. Usage: bash job.sh gpu1|gpu0 <card uuid>      started by waiter.sh only
#   gpu1: two-window start check with the real NDPNet weight, A (S0 over 5,858 windows, seeds 06 07 08, two passes each, every
#         pass a new process on this card), B (95 windows, zero arms main N1 N2, seed 06, in five parts)
#   gpu0: two-window start check for DenseTNT, D (zero N1 on the 95 windows, seed 06, with 1, 2 and 3 processes on this card)
# Every item ends with one line "ITEM <name> <DONE|FAILED|YIELDED|NOT_RUN> rc=<n>" in the log and in results/. A failure stops the rest
# of its own lane only. Before each run: no YIELD file, / at or above LINE, card without compute processes (else up to 30
# readings, then the lane stops). timeout ends only the run it started. Reads no labels. Deletes nothing. Writes only under J.
set -u
LANE=$1; GPU=$2
J=/home/thsxw/cl1147_118_abd
LINE=32000000000
PY=/home/thsxw/cl820/cl823/venv/bin/python
N=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
H=/home/thsxw/ndp_hours118_20261211
Z=/home/thsxw/dense_n1zero118_20261213
R=/home/thsxw/ndpnet_womd_prep_20261202
OLD=/home/thsxw/dense_x118_20261211/run/N1_0.sqlite
DCK=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261006/last.pt
mkdir -p "$J/tmp_$LANE" "$J/runs" "$J/checks" "$J/results"
export TMPDIR="$J/tmp_$LANE" XDG_CACHE_HOME="$J/tmp_$LANE" XDG_CONFIG_HOME="$J/tmp_$LANE" MPLCONFIGDIR="$J/tmp_$LANE" TORCH_HOME="$J/tmp_$LANE" CUDA_CACHE_PATH="$J/tmp_$LANE"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
case $LANE in
  gpu1) export N0_MAIN_ENTRY="$H/entry" N0_SOURCES="$H/sources" ;;
  gpu0) export N0_MAIN_ENTRY="$Z/entry" N0_SOURCES="$Z/sources" ;;
  *) echo "unknown lane $LANE"; exit 2 ;;
esac
ck() { case $1 in 20261008) echo "$R/formal_08/20261008/epoch32.ckpt" ;; *) echo "$R/formal_06_07/$1/epoch32.ckpt" ;; esac; }
log() { echo "$(date -Is) $LANE $*"; }
item() { local st=$2; [ "$3" = 91 ] && [ "$st" = FAILED ] && st=YIELDED; log "ITEM $1 $st rc=$3 ${4:-}"; echo "ITEM $1 $st rc=$3 ${4:-}" > "$J/results/$1.txt"; }
free_bytes() { df -B1 --output=avail / | tail -1 | tr -d ' '; }
apps() { nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader | grep "$GPU" | tr '\n' ';'; }
card_free() { local a; a=$(nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader) || return 1; ! echo "$a" | grep -q "$GPU"; }  # a failed query counts as busy
guard() {  # 0 go on; 91 yield; 92 space; 93 card busy
  local k=0 f
  while :; do
    [ -e "$J/YIELD" ] && { log "YIELD_BEFORE $1"; return 91; }
    f=$(free_bytes); [ "$f" -ge "$LINE" ] || { log "LOW_SPACE $1 $f"; return 92; }
    card_free && return 0
    k=$((k + 1)); log "WAIT_CARD $1 $(apps)"; [ "$k" -gt 30 ] && return 93
    sleep 60
  done
}
start() {  # tag limit_s command... : starts one run in the background, its PID in CHILD
  local tag=$1 lim=$2; shift 2
  log "RUN_START $tag card $(nvidia-smi -i "$GPU" --query-gpu=name,uuid,driver_version,memory.used,utilization.gpu --format=csv,noheader) free $(free_bytes) load $(cut -d' ' -f1-3 /proc/loadavg)"
  env CUDA_VISIBLE_DEVICES="$GPU" timeout --signal=TERM "$lim" "$PY" -B "$@" > "$J/runs/$tag.log" 2>&1 &
  CHILD=$!
}
finish() {  # tag pid
  local frc; wait "$2"; frc=$?
  log "RUN_END $1 rc=$frc $(tail -1 "$J/runs/$1.log" | cut -c1-420)"
  return "$frc"
}
one() {  # tag limit_s command...
  local c; guard "$1" || return $?
  start "$@"; c=$CHILD; sleep 20; log "RUNNING $1 parent pid $c apps [$(apps)]"
  finish "$1" "$c"
}
cpu() { env CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$@"; }
n0() { echo "$J/code/n0_ledger_r4.py --model $1 --seed $2 --checkpoint $3 --inputs $N --device cuda:0"; }

item_a() {  # 0 all done; first non-zero code otherwise
  local s p rc
  one a_smoke 1800 "$J/code/run_audited.py" "$J/checks/a_smoke_opened.json" $(n0 ndpnet 20261006 "$(ck 20261006)") --output "$J/runs/a_smoke" \
    --arms S0:0,main:0,N1:0,N2:0 --windows "$J/lists/smoke_windows.txt" || return $?
  cpu "$J/code/check_zero_arms_r2.py" "$N/windows.jsonl" "$J/checks/a_smoke.json" "$J/runs/a_smoke=$J/lists/smoke_windows.txt" || return $?
  log "START_CHECK_OK ndpnet"
  for s in 20261006 20261007 20261008; do
    for p in 1 2; do one "a_${s}_p$p" 3600 $(n0 ndpnet "$s" "$(ck "$s")") --output "$J/runs/a_${s}_p$p" --arms S0:0 || return $?; done
    cpu "$J/code/compare_repeat.py" "$s" "$J/runs/a_${s}_p1" "$J/runs/a_${s}_p2" "$N/windows.jsonl" "$J/code/expected.json" "$J/checks/a_$s.json"; rc=$?
    log "COMPARE_EXIT $s $rc"; [ "$rc" = 0 ] || return "$rc"
  done
}
item_b() {
  local b pairs
  pairs=""
  for b in 0 1 2 3 4; do
    one "b_$b" 7200 $(n0 ndpnet 20261006 "$(ck 20261006)") --output "$J/runs/b_$b" --arms main:0,N1:0,N2:0 --rotate --windows "$J/lists/b_$b.txt" || return $?
    pairs="$pairs $J/runs/b_$b=$J/lists/b_$b.txt"
  done
  cpu "$J/code/check_zero_arms_r2.py" "$N/windows.jsonl" "$J/checks/b.json" $pairs
}
item_d() {
  local k i c rc sp bad pids
  one d_smoke 1800 "$J/code/run_audited.py" "$J/checks/d_smoke_opened.json" $(n0 densetnt 20261006 "$DCK") --output "$J/runs/d_smoke" \
    --arms N1:0 --windows "$J/lists/smoke_windows.txt" || return $?
  log "START_CHECK_OK densetnt"
  for k in 1 2 3; do
    guard "d_k$k" || return $?
    pids=""
    for i in $(seq 1 "$k"); do
      start "d_k${k}_p$i" 10800 $(n0 densetnt 20261006 "$DCK") --output "$J/runs/d_k${k}_p$i" --arms N1:0 --windows "$J/lists/first_hour_windows.txt"; pids="$pids $CHILD"
    done
    sampler "$J/checks/d_k$k.samples" "$J/checks/d_k$k.end" & sp=$!
    i=0; bad=0
    for c in $pids; do i=$((i + 1)); finish "d_k${k}_p$i" "$c" || bad=$?; done
    date -Is > "$J/checks/d_k$k.end"; wait "$sp"
    [ "$bad" = 0 ] || return "$bad"
    for i in $(seq 1 "$k"); do
      cpu "$J/code/check_n1zero.py" pc "$OLD" "$J/lists/first_hour_windows.txt" "$J/checks/d_k${k}_p$i.json" "$J/runs/d_k${k}_p$i" > "$J/checks/d_k${k}_p$i.txt" 2>&1; rc=$?
      log "ROWS_VS_12_11 d_k${k}_p$i exit $rc (0 all rows bitwise equal, 3 not equal: a reading)"; [ "$rc" = 0 ] || [ "$rc" = 3 ] || return "$rc"
    done
  done
  cpu "$J/code/speed_d.py" "$J" "$J/checks/d.json"
}
sampler() { while [ ! -e "$2" ]; do echo "$(date +%s) $(nvidia-smi -i "$GPU" --query-gpu=utilization.gpu,memory.used,power.draw --format=csv,noheader) apps $(apps | tr -cd ';' | wc -c) load $(cut -d' ' -f1 /proc/loadavg)"; sleep 10; done > "$1"; }

if [ "$LANE" = gpu1 ]; then
  item_a; ra=$?
  if [ "$ra" = 0 ]; then item A DONE 0; else item A FAILED "$ra"; item B NOT_RUN "$ra" "A did not finish"; exit "$ra"; fi
  item_b; rb=$?
  if [ "$rb" = 0 ]; then item B DONE 0; else item B FAILED "$rb"; fi
  exit "$rb"
fi
item_d; rd=$?
if [ "$rd" = 0 ]; then item D DONE 0; else item D FAILED "$rd"; fi
exit "$rd"
