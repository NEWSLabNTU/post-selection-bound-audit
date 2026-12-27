# CL1014 phase A rehearsal r2x on 241 (PLAN_AMENDMENT_02): r2 builder unchanged (code_r2, manifest re-checked) on
# 471 scenes; readback; same-host determinism against R1s. CPU, nice 19, idle I/O. Writes code_r2x and cases_r2/R1x.
set -u
export LC_ALL=C
RH=/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal
CODE=$RH/code_r2
IN=$RH/code_r2x
CASES=$RH/cases_r2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "CLOCK_START $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
df -B1 "$(readlink -f $RH)"
FREE=$(df -B1 --output=avail "$(readlink -f $RH)" | tail -1)
if [ "$FREE" -lt 20000000000 ]; then echo "STOP free $FREE below 20000000000"; exit 2; fi
if [ -e $IN ] || [ -e $CASES/R1x ]; then echo "STOP r2x folders exist"; exit 2; fi
( cd $CODE && sha256sum -c MANIFEST.sha256 | grep -v ': OK$'; echo "MANIFEST_RC ${PIPESTATUS[0]}" )
mkdir -p $IN
echo "__LIST_HEX__" | $PY -I -B -c "import sys,binascii;open('$IN/REHEARSAL_WINDOWS_00008_471.jsonl','xb').write(binascii.unhexlify(sys.stdin.read().strip()))"
echo "__PLAN_HEX__" | $PY -I -B -c "import sys,binascii;open('$IN/plan_R1x.json','xb').write(binascii.unhexlify(sys.stdin.read().strip()))"
sha256sum $IN/REHEARSAL_WINDOWS_00008_471.jsonl $IN/plan_R1x.json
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
run R1x $PY -B -s $CODE/build_eval_wf_r2.py $IN/plan_R1x.json __SHA_R1x__
run P3_R1x $PY -B -s $CODE/readback_check.py $CASES/R1x/out $IN/REHEARSAL_WINDOWS_00008_471.jsonl
run P4_same_R1x $PY -B -s $CODE/compare_digests.py $CASES/R1s/out/record_digests.jsonl $CASES/R1x/out/record_digests.jsonl
echo "== R1x receipt"
cat $CASES/R1x/out/build_receipt.json
echo "== R1x record digests"
sha256sum $CASES/R1x/out/record_digests.jsonl
cat $CASES/R1x/out/record_digests.jsonl
echo "== sizes"
du -sb $RH $CASES/R1x/out $CASES/R1x/out/0.h5
df -B1 "$(readlink -f $RH)"
echo "CLOCK_END $(date '+%F %T %z')"
