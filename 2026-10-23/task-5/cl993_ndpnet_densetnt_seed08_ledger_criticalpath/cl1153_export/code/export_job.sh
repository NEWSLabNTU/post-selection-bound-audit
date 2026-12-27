# CL1153 on 133: small export of seed 06 (12 windows), independent check, required failures, then the three full exports, each checked
# against its source. CPU only, nice 19, one thread. Any non-zero exit stops the job. Sources are opened read-only. Deletes nothing.
# Writes only under J. Started in tmux session cl1153_export by start133_01.sh.
set -u
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
J=$W/cl1153_recv_export
PY=$W/venv/bin/python
ONE=9676711982
KEEP=10000000000
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= TMPDIR="$J/tmp"
log() { echo "$(date -Is) $*"; }
end() { log "JOB_END $1 rc=$2 free $(free)"; echo "$(date -Is) $1 rc=$2" > "$J/ENDED"; exit "$2"; }
free() { df -B1 --output=avail /mnt/p5plus | tail -1 | tr -d ' '; }
step() { n=$1; shift; log "STEP $n"; nice -n 19 "$PY" -B "$@"; rc=$?; log "STEP_EXIT $n $rc"; [ "$rc" = 0 ] || end "failed $n" "$rc"; }
mkdir -p "$J/tmp" "$J/small" "$J/full"
log "JOB_START pid $$ free $(free) load $(cut -d' ' -f1-3 /proc/loadavg)"
step small_export "$J/code/export_first30.py" "$J/code/config_133.json" 20261006 "$J/small" 12
step small_verify "$J/code/verify_first30.py" "$J/code/config_133.json" 20261006 "$J/small" "$J/small/verify.json"
step must_fail "$J/code/must_fail.py" "$J/code/config_133.json" 20261006 "$J/small" "$J/must_fail"
left=3
for s in 20261006 20261007 20261008; do
  f=$(free); after=$((f - left * ONE)); log "SPACE seed $s free $f after the remaining $left files $after"
  [ "$after" -ge "$KEEP" ] || end "space below the line before $s" 9
  step "export_$s" "$J/code/export_first30.py" "$J/code/config_133.json" "$s" "$J/full"
  step "verify_$s" "$J/code/verify_first30.py" "$J/code/config_133.json" "$s" "$J/full" "$J/full/densetnt_${s}_verify.json"
  left=$((left - 1))
done
log "FILES"; ls -l --time-style=full-iso "$J/full"; sha256sum "$J"/full/*.json "$J"/full/*.jsonl
end "all three done" 0
