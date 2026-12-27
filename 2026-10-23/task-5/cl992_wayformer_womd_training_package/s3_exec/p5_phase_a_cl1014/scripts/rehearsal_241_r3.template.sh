# CL1014-03 Q2 rehearsal r3 on 241 (PLAN_AMENDMENT_03), training shard 00008 only: the scan builder r3 lists every
# window the native transform cannot process and writes no cache. CPU, nice 19, idle I/O. Writes code_r3 and cases_r3.
set -u
export LC_ALL=C
RH=/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal
CODE=$RH/code_r3
CASES=$RH/cases_r3
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "CLOCK_START $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
df -B1 "$(readlink -f $RH)"
FREE=$(df -B1 --output=avail "$(readlink -f $RH)" | tail -1)
if [ "$FREE" -lt 20000000000 ]; then echo "STOP free $FREE below 20000000000"; exit 2; fi
if [ -e $CODE ] || [ -e $CASES ]; then echo "STOP r3 folders exist"; exit 2; fi
mkdir -p $CODE $CASES
echo "__HEX__" | $PY -I -B -c "import sys,binascii,io,tarfile; tarfile.open(fileobj=io.BytesIO(binascii.unhexlify(sys.stdin.read().strip()))).extractall('$CODE')"
( cd $CODE && sha256sum -c MANIFEST.sha256 | grep -v ': OK$'; echo "MANIFEST_RC ${PIPESTATUS[0]}" )
cp -r $RH/code_r2/unitraj_copy $CODE/unitraj_copy
( cd $CODE && sha256sum unitraj_copy/unitraj/datasets/*.py unitraj_copy/unitraj/utils/visualization.py )
sha256sum $RH/code_r2/REHEARSAL_WINDOWS_00008.jsonl $RH/code_r2x/REHEARSAL_WINDOWS_00008_471.jsonl $RH/cases_r2/R1x/out/record_digests.jsonl
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
export TMPDIR=$RH/runtime/tmp MPLCONFIGDIR=$RH/runtime/mpl XDG_CACHE_HOME=$RH/runtime/cache
run() {
  local name=$1; shift
  mkdir -p $CASES/$name
  local t0=$(date +%s)
  ( cd $CASES/$name && nice -n 19 ionice -c3 "$@" ) > $CASES/$name/console.txt 2>&1
  local rc=$?
  echo "CASE $name rc=$rc seconds=$(( $(date +%s) - t0 ))"
  grep -v "Warning\|warn(\|font_manager" $CASES/$name/console.txt | tail -5 | sed 's/^/    /'
}
run S1 $PY -B -s $CODE/build_eval_wf_r3.py $CODE/plan_S1.json __SHA_S1__
run S1_check $PY -B -s $CODE/scan_check.py $CASES/S1/console.txt $CASES/S1/out d4bb633f88acba2e
run S2 $PY -B -s $CODE/build_eval_wf_r3.py $CODE/plan_S2.json __SHA_S2__
run S2_P3 $PY -B -s $CODE/readback_check.py $CASES/S2/out $RH/code_r2x/REHEARSAL_WINDOWS_00008_471.jsonl
run S2_same_R1x $PY -B -s $CODE/compare_digests.py $RH/cases_r2/R1x/out/record_digests.jsonl $CASES/S2/out/record_digests.jsonl
run V8 $PY -B -s $CODE/build_eval_wf_r3_V8_no_scan_stop.py $CODE/plan_V8.json __SHA_V8__
run V8_check $PY -B -s $CODE/scan_check.py $CASES/V8/console.txt $CASES/V8/out d4bb633f88acba2e
ls -l $CASES/S1 $CASES/V8 $CASES/V8/out 2>&1
echo "== sizes"
du -sb $RH $CASES
df -B1 "$(readlink -f $RH)"
echo "CLOCK_END $(date '+%F %T %z')"
