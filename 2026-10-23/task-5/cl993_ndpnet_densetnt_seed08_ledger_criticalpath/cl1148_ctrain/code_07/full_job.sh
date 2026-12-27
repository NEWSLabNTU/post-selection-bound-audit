# CL1148 full run on 118, one part. Usage: bash full_job.sh common | lane <densetnt|ndpnet> <card uuid> | tables      started by wait_full.sh only
#   common: model-independent arrays: the trial's 66 records for the start check, then all ego records, 100 roots, CPU; run once per start, never by two lanes at a time
#   lane:   start check (the trial's 66 records on the card against the trial's CPU predictions), then all ego records, three seeds, one model, one process on one card
#   tables: both models, three seeds: table, second computation, format; then the silence check over every log; CPU
# Finished roots are skipped after a digest check, so a part that stopped goes on where it was. Reads no evaluation data. Deletes nothing.
set -u
H=/home/thsxw/cl1148_ctrain; B=/mnt/renegade/thsxw/cl1148_ctrain; N=/home/thsxw/ndpnet_womd_prep_20261202; PY=/home/thsxw/cl820/cl823/venv/bin/python
TRIAL=trial_03; START=start_01; LG=$H/logs_full; T=$H/tmp_full
mkdir -p "$LG" "$T"
export TMPDIR=$T XDG_CACHE_HOME=$T XDG_CONFIG_HOME=$T MPLCONFIGDIR=$T TORCH_HOME=$T CUDA_CACHE_PATH=$T PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
log() { echo "$(date -Is) $*"; }
step() {  # name command... : one program, its output to a log of its own (a new one at each start)
  local n=$1 k=1 rc; shift; while [ -e "$LG/$n.$k.log" ]; do k=$((k + 1)); done
  log "STEP $n start $k free $(df -B1 --output=avail /mnt/renegade | tail -1 | tr -d ' ')"; nice -n 19 "$PY" -B "$@" > "$LG/$n.$k.log" 2> "$LG/$n.$k.err"; rc=$?
  log "STEP_EXIT $n $rc $(tail -1 "$LG/$n.$k.log" | cut -c1-200)"; return "$rc"
}
case $1 in
  common) export CL1148_SET=$START; step start_common "$H/code/ego_arrays.py" arrays training-00008 66 || exit $?
    export CL1148_SET=full_v1; step common "$H/code/ego_arrays.py" arrays-all ;;
  lane) M=$2; GPU=$3; [ "$M" = ndpnet ] && export PYTHONPATH=$N/deps
    export CL1148_SET=$START CUDA_VISIBLE_DEVICES=$GPU
    step "start_forward_$M" "$H/code/forward_train.py" "$M" cuda:0 training-00008 || exit $?
    [ "$M" = ndpnet ] && TRIAL=trial_05   # the same 66 records on the CPU with the card's rule for a capped neighbour search
    step "start_check_$M" "$H/code/start_check.py" "$M" "$TRIAL" || exit $?
    export CL1148_SET=full_v1; step "forward_$M" "$H/code/forward_train.py" "$M" cuda:0 all ;;
  tables) export CL1148_SET=full_v1; R=0
    for m in densetnt ndpnet; do for s in 20261006 20261007 20261008; do
      if [ ! -e "$B/full_v1/tables/C_TRAIN_${m}_${s}_META.json" ]; then step "table_${m}_$s" "$H/code/build_table.py" $m $s "$B/full_v1/tables" all || { R=1; continue; }; fi
      step "recompute_${m}_$s" "$H/code/recompute_table.py" $m $s "$B/full_v1/tables" all || R=1
      step "format_${m}_$s" "$H/code/check_format.py" "$B/full_v1/tables/C_TRAIN_${m}_$s.npz" || R=1
    done; done
    step silence "$H/code/check_silence.py" "$B/full_v1/tables" "$LG"/*.log "$LG"/*.err || R=1
    exit $R ;;
  *) exit 2 ;;
esac
