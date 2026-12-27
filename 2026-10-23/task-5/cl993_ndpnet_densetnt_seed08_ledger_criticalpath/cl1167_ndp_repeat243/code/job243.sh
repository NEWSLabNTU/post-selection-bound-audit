# CL1167 section 2 on 243: item A of CL1147 (job.sh 63d71f32...) with 243's paths and card. Started in tmux cl1167_ndp by start243_NN.sh; may be started again: finished passes are kept, a broken one gets a new folder.
#   source digests, two-window start check, S0 over 5,858 windows for seeds 06 07 08, two passes each, every pass a new process; then each pass pair against each other and, for 06 and 08, against 243's formal ledger (read only).
# Others' processes on the card do not hold it back (CL1167); it needs 8,000 MiB free on the card and 100 GB on /mnt/disk1. Reads no labels. Deletes nothing. Writes only under J.
set -u
J=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; B=${A}_s08_20261211
GPU=GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb; PY=$A/venv/bin/python; N=$A/native_v1
mkdir -p "$J/tmp" "$J/runs" "$J/checks"
export TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp" CUDA_CACHE_PATH="$J/tmp"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY="$A/entry" N0_SOURCES="$A/sources"
ck() { case $1 in 20261008) echo "$B/weights/epoch32.ckpt" ;; *) echo "$J/weights/$1/epoch32.ckpt" ;; esac; }
log() { echo "$(date -Is) $*"; }
stop() { log "JOB_END rc=$2 $1"; exit "$2"; }
cpu() { env CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$@"; }
n0() { echo "$J/code/n0_ledger_r4.py --model ndpnet --seed $1 --checkpoint $(ck "$1") --inputs $N --device cuda:0"; }
one() {  # tag limit_s command...
  local tag=$1 lim=$2 k=0 m f rc; shift 2
  while :; do
    [ -e "$J/YIELD" ] && stop "YIELD before $tag" 91
    f=$(df -B1 --output=avail /mnt/disk1 | tail -1 | tr -d ' '); [ "$f" -ge 100000000000 ] || stop "LOW_SPACE $f before $tag" 92
    m=$(nvidia-smi -i "$GPU" --query-gpu=memory.free --format=csv,noheader,nounits) || m=0
    [ "$m" -ge 8000 ] && break
    k=$((k + 1)); log "WAIT_MEMORY $tag free $m MiB"; [ "$k" -gt 120 ] && stop "card memory short for 120 readings" 93; sleep 60
  done
  log "RUN_START $tag free card MiB $m load $(cut -d' ' -f1-3 /proc/loadavg) apps [$(nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | tr '\n' ';')]"
  env CUDA_VISIBLE_DEVICES="$GPU" timeout --signal=TERM "$lim" "$PY" -B "$@" > "$J/runs/$tag.log" 2>&1 &
  local c=$!; sleep 60; log "RUNNING $tag parent pid $c apps [$(nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | tr '\n' ';')]"
  wait "$c"; rc=$?; log "RUN_END $tag rc=$rc $(tail -1 "$J/runs/$tag.log" | cut -c1-300)"; return "$rc"
}
log "JOB_START pid $$ $(nvidia-smi -i "$GPU" --query-gpu=name,uuid,driver_version --format=csv,noheader)"
cpu "$J/code/check_sources243.py" "$J/code/expected.json" "$A" || stop "source digests" 2
for s in 20261006 20261007 20261008; do echo "$s $(sha256sum "$(ck $s)")"; done
if [ ! -e "$J/checks/START_OK" ]; then
  t=a_smoke_$(date +%H%M%S)
  one "$t" 3600 "$J/code/run_audited243.py" "$J/checks/${t}_opened.json" $(n0 20261006) --output "$J/runs/$t" --arms S0:0,main:0,N1:0,N2:0 --windows "$J/lists/smoke_windows.txt" || stop "start check $t" $?
  cpu "$J/code/check_zero_arms_r2.py" "$N/windows.jsonl" "$J/checks/$t.json" "$J/runs/$t=$J/lists/smoke_windows.txt" || stop "start check rows" $?
  date -Is > "$J/checks/START_OK"; log "START_CHECK_OK"
fi
R=0
for s in 20261006 20261007 20261008; do
  for p in 1 2; do
    k=1; while [ -e "$J/runs/a_${s}_p${p}_t$k" ] && [ ! -e "$J/runs/a_${s}_p${p}_t$k.DONE" ]; do k=$((k + 1)); done
    [ -e "$J/runs/a_${s}_p${p}_t$k.DONE" ] || { one "a_${s}_p${p}_t$k" 21600 $(n0 "$s") --output "$J/runs/a_${s}_p${p}_t$k" --arms S0:0 || stop "pass $s $p" $?; date -Is > "$J/runs/a_${s}_p${p}_t$k.DONE"; }
    eval "d$p=$J/runs/a_${s}_p${p}_t$k"
  done
  [ -e "$J/checks/a_$s.json" ] || { cpu "$J/code/compare_repeat.py" "$s" "$d1" "$d2" "$N/windows.jsonl" "$J/code/expected.json" "$J/checks/a_$s.json"; rc=$?; log "COMPARE_EXIT $s $rc"; [ "$rc" = 0 ] || R=$rc; }
  case $s in 20261006) F=$A/ledger_ndpnet_20261006 ;; 20261008) F=$B/ledger_ndpnet_20261008 ;; *) F= ;; esac
  if [ -z "$F" ]; then log "FORMAL_NOT_COMPARED $s the formal ledger is not in the two released folders"; continue; fi
  for p in 1 2; do eval "d=\$d$p"; [ -e "$J/checks/formal_${s}_p$p.json" ] || { cpu "$J/code/compare_formal.py" "$s" "$F" "$d" "$N/windows.jsonl" "$J/code/expected.json" "$J/checks/formal_${s}_p$p.json"; rc=$?; log "FORMAL_EXIT $s p$p $rc"; [ "$rc" = 0 ] || R=$rc; }; done
done
log "JOB_END rc=$R ALL_END"
