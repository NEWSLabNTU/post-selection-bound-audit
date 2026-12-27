# CL1014 phase A rehearsal r2 on 241 (r1 stopped at the converted-root link, PLAN_AMENDMENT_01) (CPU, nice 19, idle I/O). Writes only under the rehearsal folder of the access
# block; opens no evaluation scene (R0 reads the registered window list only); every case's console is kept.
set -u
export LC_ALL=C
RH=/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal
CODE=$RH/code_r2
CASES=$RH/cases_r2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
REPOS=/mnt/evo/thsxw/unitraj_av2_v1/repos
VIS=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/utils/visualization.py
echo "CLOCK_START $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
df -B1 /mnt/evo "$(readlink -f $RH)"
if [ -e $CODE ] || [ -e $CASES ]; then echo "STOP r2 folders exist"; exit 2; fi
echo "== real target filesystem (womd_train is a link)"; readlink -f $RH; df -B1 "$(readlink -f $RH)"
FREE=$(df -B1 --output=avail "$(readlink -f $RH)" | tail -1)
if [ "$FREE" -lt 20000000000 ]; then echo "STOP free $FREE below 20000000000"; exit 2; fi
mkdir -p $CODE $CASES $RH/runtime/tmp $RH/runtime/mpl $RH/runtime/cache
echo "__HEX__" | $PY -I -B -c "import sys,binascii,io,tarfile; tarfile.open(fileobj=io.BytesIO(binascii.unhexlify(sys.stdin.read().strip()))).extractall('$CODE')"
echo "== code manifest"
( cd $CODE && sha256sum -c MANIFEST.sha256 | grep -v ': OK$'; echo "MANIFEST_RC ${PIPESTATUS[0]}" )
echo "== visualization.py (bound on 142: 55b79348...)"
sha256sum $VIS
mkdir -p $CODE/unitraj_copy/unitraj/utils
cp $VIS $CODE/unitraj_copy/unitraj/utils/visualization.py
echo "== repos"
ls -ld $REPOS/MetaDrive $REPOS/ScenarioNet
( cd $REPOS/MetaDrive && git rev-parse HEAD 2>&1 | head -1 ); ( cd $REPOS/ScenarioNet && git rev-parse HEAD 2>&1 | head -1 )
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONPATH=$REPOS/MetaDrive:$REPOS/ScenarioNet
export TMPDIR=$RH/runtime/tmp MPLCONFIGDIR=$RH/runtime/mpl XDG_CACHE_HOME=$RH/runtime/cache
run() {  # run NAME CMD... : console in $CASES/NAME/console.txt; prints rc and the last lines
  local name=$1; shift
  mkdir -p $CASES/$name
  local t0=$(date +%s)
  ( cd $CASES/$name && nice -n 19 ionice -c3 "$@" ) > $CASES/$name/console.txt 2>&1
  local rc=$?
  echo "CASE $name rc=$rc seconds=$(( $(date +%s) - t0 ))"
  grep -v "Warning\|warn(" $CASES/$name/console.txt | tail -4 | sed 's/^/    /'
}
B="$PY -B -s $CODE/build_eval_wf_r2.py"
run R0  $B $CODE/plan_R0.json  __SHA_R0__
run R1s $B $CODE/plan_R1s.json __SHA_R1s__
run R1  $B $CODE/plan_R1.json  __SHA_R1__
run P3_R1  $PY -B -s $CODE/readback_check.py $CASES/R1/out  $CODE/REHEARSAL_WINDOWS_00008.jsonl
run P3_R1s $PY -B -s $CODE/readback_check.py $CASES/R1s/out $CODE/REHEARSAL_WINDOWS_00008_first3.jsonl
run P4_same $PY -B -s $CODE/compare_digests.py $CASES/R1s/out/record_digests.jsonl $CASES/R1/out/record_digests.jsonl
run V1A $B $CODE/plan_V1A.json __SHA_V1A__
run V1B $B $CODE/plan_V1B.json __SHA_V1B__
run V2  $PY -B -s $CODE/build_eval_wf_r2_V2_no_clear.py  $CODE/plan_V2.json __SHA_V2__
run V4  $PY -B -s $CODE/build_eval_wf_r2_V4_map_range.py $CODE/plan_V4.json __SHA_V4__
run V4_compare $PY -B -s $CODE/compare_digests.py $CASES/R1s/out/record_digests.jsonl $CASES/V4/out/record_digests.jsonl
K=$(head -1 $CODE/REHEARSAL_WINDOWS_00008_first3.jsonl | $PY -I -B -c "import sys,json;print(json.loads(sys.stdin.read())['window_id'])")
mkdir -p $CASES/V3 $CASES/V5
cp -r $CASES/R1s/out $CASES/V3/out
cp -r $CASES/R1s/out $CASES/V5/out
run V3_alter $PY -B -s $CODE/alter_copy.py inject $CASES/V3/out $K
run V3  $PY -B -s $CODE/readback_check.py $CASES/V3/out $CODE/REHEARSAL_WINDOWS_00008_first3.jsonl
run V5_alter $PY -B -s $CODE/alter_copy.py bump $CASES/V5/out $K
run V5_dump  sh -c "$PY -B -s $CODE/dump_digests.py $CASES/V5/out > $CASES/V5/dump.jsonl"
run V5  $PY -B -s $CODE/compare_digests.py $CASES/R1s/out/record_digests.jsonl $CASES/V5/dump.jsonl
run P4_dump_R1s sh -c "$PY -B -s $CODE/dump_digests.py $CASES/R1s/out > $CASES/P4_dump_R1s/dump.jsonl"
run P4_dump_same $PY -B -s $CODE/compare_digests.py $CASES/R1s/out/record_digests.jsonl $CASES/P4_dump_R1s/dump.jsonl
run V6  $B $CODE/plan_V6.json __SHA_V6__
ls -ld /mnt/evo/thsxw/womd_train/cl992_p5_outside 2>&1
echo "== R1 receipt"
cat $CASES/R1/out/build_receipt.json
echo "== R1 record digests"
sha256sum $CASES/R1/out/record_digests.jsonl
cat $CASES/R1/out/record_digests.jsonl
echo "== sizes"
du -sb $RH $CASES/R1/out/0.h5
df -B1 /mnt/evo "$(readlink -f $RH)"
echo "CLOCK_END $(date '+%F %T %z')"
