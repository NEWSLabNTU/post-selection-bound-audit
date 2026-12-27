# CL1148 trial on 118: CPU only, nice 19, one thread per process, 66 ego records of one root, three seeds per model (198 forwards per model).
# Usage: bash trial_job.sh <session name>. Any non-zero exit stops the job. Deletes nothing.
set -u
H=/home/thsxw/cl1148_ctrain; export CL1148_SET=trial_$1; O=/mnt/renegade/thsxw/cl1148_ctrain/$CL1148_SET; ROOT=training-00008; SID=$1; LG=$H/logs_$SID
PY=/home/thsxw/cl820/cl823/venv/bin/python; N=/home/thsxw/ndpnet_womd_prep_20261202
mkdir -p "$LG" "$H/tmp" "$O"
export TMPDIR=$H/tmp XDG_CACHE_HOME=$H/tmp XDG_CONFIG_HOME=$H/tmp MPLCONFIGDIR=$H/tmp TORCH_HOME=$H/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
log() { echo "$(date -Is) $*"; }
step() { n=$1; shift; log "STEP $n"; nice -n 19 "$PY" -B "$@" > "$LG/$n.log" 2> "$LG/$n.err"; rc=$?; cat "$LG/$n.log"; tail -c 1500 "$LG/$n.err" >&2; log "STEP_EXIT $n $rc"; [ "$rc" = 0 ] || { log "JOB_END failed $n rc=$rc"; echo "$n rc=$rc" > "$LG/ENDED"; exit "$rc"; }; }
log "JOB_START trial $SID pid $$"; log "FREE $(df -B1 --output=avail /mnt/renegade | tail -1 | tr -d ' ')"
step common "$H/code/ego_arrays.py" arrays $ROOT 66
step dense "$H/code/forward_train.py" densetnt cpu $ROOT
PYTHONPATH=$N/deps step ndpnet "$H/code/forward_train.py" ndpnet cpu $ROOT
for m in densetnt ndpnet; do for s in 20261006 20261007 20261008; do
  step "table_${m}_$s" "$H/code/build_table.py" $m $s "$O/trial_tables" $ROOT
  step "recompute_${m}_$s" "$H/code/recompute_table.py" $m $s "$O/trial_tables" $ROOT
  step "format_${m}_$s" "$H/code/check_format.py" "$O/trial_tables/C_TRAIN_${m}_$s.npz"
done; done
step must_fail "$H/code/must_fail.py" $ROOT "$H/must_fail_$SID"
step silence "$H/code/check_silence.py" "$O/trial_tables" "$LG"/common.log "$LG"/dense.log "$LG"/ndpnet.log "$LG"/table_*.log "$LG"/recompute_*.log "$LG"/format_*.log "$LG"/must_fail.log "$LG"/*.err
log "FREE $(df -B1 --output=avail /mnt/renegade | tail -1 | tr -d ' ')"; ls -l "$O"/common "$O"/pred/*/* "$O"/trial_tables; log "JOB_END trial rc=0"; echo "trial rc=0" > "$LG/ENDED"
