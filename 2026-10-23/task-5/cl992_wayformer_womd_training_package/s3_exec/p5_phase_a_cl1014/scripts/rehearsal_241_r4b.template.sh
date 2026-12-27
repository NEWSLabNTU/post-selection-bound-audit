# CL1014-04 rehearsal r4b on 241 (scalar_argsort SMALL_QUICKSORT 15) (PLAN_AMENDMENT_04), training shard 00008 only: T0 self-test of scalar_argsort under
# numpy's default (must differ) and with NPY_DISABLE_CPU_FEATURES='AVX2' (must equal); R4 = builder r4 on the 471-row
# list with readback; its record digests are printed for the comparison with 142 on the PC. CPU, nice 19, idle I/O.
set -u
export LC_ALL=C
RH=/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal
CODE=$RH/code_r4b
CASES=$RH/cases_r4b
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "CLOCK_START $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
df -B1 "$(readlink -f $RH)"
FREE=$(df -B1 --output=avail "$(readlink -f $RH)" | tail -1)
if [ "$FREE" -lt 20000000000 ]; then echo "STOP free $FREE below 20000000000"; exit 2; fi
if [ -e $CODE ] || [ -e $CASES ]; then echo "STOP r4b folders exist"; exit 2; fi
mkdir -p $CODE $CASES
echo "__HEX__" | $PY -I -B -c "import sys,binascii,io,tarfile; tarfile.open(fileobj=io.BytesIO(binascii.unhexlify(sys.stdin.read().strip()))).extractall('$CODE')"
( cd $CODE && sha256sum -c MANIFEST.sha256 | grep -v ': OK$'; echo "MANIFEST_RC ${PIPESTATUS[0]}" )
cp -r $RH/code_r2/unitraj_copy $CODE/unitraj_copy
( cd $CODE && sha256sum unitraj_copy/unitraj/datasets/*.py unitraj_copy/unitraj/utils/visualization.py )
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
  grep -v "Warning\|warn(\|font_manager" $CASES/$name/console.txt | tail -4 | sed 's/^/    /'
}
run T0_default $PY -B -s $CODE/selftest_argsort.py $CODE
run T0_noavx2 env NPY_DISABLE_CPU_FEATURES=AVX2 $PY -B -s $CODE/selftest_argsort.py $CODE
run R4b $PY -B -s $CODE/build_eval_wf_r4.py $CODE/plan_R4b.json __SHA_R4b__
run R4b_P3 $PY -B -s $CODE/readback_check.py $CASES/R4b/out $RH/code_r2x/REHEARSAL_WINDOWS_00008_471.jsonl
echo "== R4b receipt (argsort calls)"
grep -A4 '"argsort_calls_by_line"' $CASES/R4b/out/build_receipt.json
grep '"build_seconds"' $CASES/R4b/out/build_receipt.json
echo "== R4b record digests"
sha256sum $CASES/R4b/out/record_digests.jsonl
cat $CASES/R4b/out/record_digests.jsonl
echo "== sizes"
du -sb $RH $CASES
echo "CLOCK_END $(date '+%F %T %z')"
