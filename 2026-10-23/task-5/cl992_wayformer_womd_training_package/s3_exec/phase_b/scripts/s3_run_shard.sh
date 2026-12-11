nvidia-smi -L
# CL992-S3 phase B (142): one writer run = the P5 audit, then the native write of one shard into one empty root.
# Copy of CL211 full_code/run_shard.sh (f7f9da76...): the same exports and runtime directories, every path under
# /tmp3/thsxw_wf/womd_v1, no conversion step (the converted shards are the relayed converted_v2 copies, P4-checked),
# the 142 training interpreter, nice 19 / ionice best-effort 7, each python step under s3_run_child.py (peak RSS).
# env: S3_RUN=pre|p7a|p7b|full  S3_SHARD=<five digits>
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 S3_SHARD=${S3_SHARD:?} S3_RUN=${S3_RUN:?} PYTHONHASHSEED=0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1
W=/tmp3/thsxw_wf/womd_v1
cd $W/code
RUNDIR=$W/logs/$S3_RUN/$S3_SHARD
test ! -e "$RUNDIR" || { echo "STOP: $RUNDIR exists"; exit 6; }
export MPLCONFIGDIR="$RUNDIR/runtime/mpl" XDG_CACHE_HOME="$RUNDIR/runtime/cache" TMPDIR="$RUNDIR/runtime/tmp" TORCH_HOME="$RUNDIR/runtime/torch"
mkdir -p "$MPLCONFIGDIR" "$XDG_CACHE_HOME" "$TMPDIR" "$TORCH_HOME"
trap 'rc=$?; printf "{\"exit_code\":%s,\"ended_at\":\"%s\"}\n" "$rc" "$(date -Iseconds)" > "$RUNDIR/pipeline_exit.json"' EXIT
export PYTHONPATH=/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet
PY=/home/thsxw/cl464/venv310/bin/python
nice -n 19 ionice -c2 -n7 $PY -B s3_run_child.py "$RUNDIR/child_config.json" -- $PY -B s3_config_wf.py
nice -n 19 ionice -c2 -n7 $PY -B s3_run_child.py "$RUNDIR/child_write.json" -- $PY -B s3_write_wf.py
df -B1 /tmp3
