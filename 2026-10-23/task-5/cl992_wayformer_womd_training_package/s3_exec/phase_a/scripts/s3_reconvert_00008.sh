nvidia-smi -L
# CL992-S3 phase B step 2 (241): one reconversion of shard 00008 into the new directory, registered tool and environment.
# Counterpart of the conversion lines of CL211 run_shard.sh (f7f9da76...): same exports, PYTHONPATH empty, env_stage0
# interpreter; every write path under /mnt/evo/thsxw/womd_train/cl992_s3.  Expects the code copies in $S3/code and the
# P1 receipt in $S3/p1/P1_RESULT.json.  Writes a receipt with the environment the interpreter saw.
set -u
S3=/mnt/evo/thsxw/womd_train/cl992_s3
PY=/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python
AVAIL=$(df -B1 --output=avail /mnt/evo | tail -1 | tr -d ' ')
echo "avail_before=$AVAIL need=11000000000"
if [ "$AVAIL" -lt 11000000000 ]; then echo "PAUSE: /mnt/evo below peak + line"; exit 5; fi
test ! -e $S3/reconvert/00008 || { echo "STOP: reconvert/00008 exists"; exit 6; }
mkdir -p $S3/reconvert $S3/reconvert_logs/00008 $S3/runtime/mpl $S3/runtime/cache $S3/runtime/tmp $S3/runtime/torch
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1
export MPLCONFIGDIR=$S3/runtime/mpl XDG_CACHE_HOME=$S3/runtime/cache TMPDIR=$S3/runtime/tmp TORCH_HOME=$S3/runtime/torch
export PYTHONPATH=''
cd $S3/code
T0=$(date -Iseconds)
nice -n 19 ionice -c2 -n7 $PY -B s3_convert_00008.py > $S3/reconvert_logs/00008/console.log 2>&1
RC=$?
TOOL=$(sha256sum s3_convert_00008.py | cut -c1-64)
printf '{"PYTHONHASHSEED":"%s","CUDA_VISIBLE_DEVICES":"%s","PYTHONPATH":"%s","interpreter":"%s","tool_sha256":"%s","exit_code":%s,"started":"%s","ended":"%s"}\n' \
  "${PYTHONHASHSEED-<unset>}" "${CUDA_VISIBLE_DEVICES-<unset>}" "${PYTHONPATH-<unset>}" "$PY" "$TOOL" "$RC" "$T0" "$(date -Iseconds)" > $S3/reconvert_logs/00008/receipt.json
cat $S3/reconvert_logs/00008/receipt.json
df -B1 /mnt/evo
exit $RC
