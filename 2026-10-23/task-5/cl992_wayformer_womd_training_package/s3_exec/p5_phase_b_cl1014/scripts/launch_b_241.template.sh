# CL1014-05 phase B on 241 (RELEASE_CL1014_05_P5_PHASE_B.md 9974f691): Wayformer WOMD evaluation inputs for the 5,858
# registered windows, builder build_eval_wf_b.py (r4b + phase B changes). Layout of the new folder T: code/, runtime/,
# INPUT_PROCESS_ACCESS.jsonl, scan_native_output.txt, builder_console.txt, readback_console.txt, and out/ (the cache,
# created by the builder only after a clean scan). CPU only, nice 19, idle I/O. Deletes nothing.
set -u
export LC_ALL=C
E=/mnt/evo/thsxw/womd_eval
T=$E/wf_eval_inputs_cl1014
WL=$E/formal_v1/cache/WINDOWS.jsonl
RHC=/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal/code_r4b
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "CLOCK_START $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
df -B1 $E
FREE=$(df -B1 --output=avail $E | tail -1)
if [ "$FREE" -lt 20000000000 ]; then echo "STOP free $FREE below 20000000000"; exit 2; fi
if [ -e $T ] || [ -L $T ]; then echo "STOP target exists before the run: $T"; exit 2; fi
mkdir -m 700 $T
mkdir -p $T/code $T/runtime/tmp $T/runtime/mpl $T/runtime/cache
echo "__HEX__" | $PY -I -B -c "import sys,binascii,io,tarfile; tarfile.open(fileobj=io.BytesIO(binascii.unhexlify(sys.stdin.read().strip()))).extractall('$T/code')"
cp -r $RHC/unitraj_copy $T/code/unitraj_copy
cp $RHC/fingerprint.py $RHC/scalar_argsort.py $RHC/readback_check.py $RHC/builder_config.json $T/code/
( cd $T/code && sha256sum -c MANIFEST.sha256 | grep -v ': OK$'; exit ${PIPESTATUS[0]} )
MRC=$?
echo "MANIFEST_RC $MRC"
if [ $MRC -ne 0 ]; then echo "STOP code manifest differs; no scene opened"; exit 2; fi
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
export TMPDIR=$T/runtime/tmp MPLCONFIGDIR=$T/runtime/mpl XDG_CACHE_HOME=$T/runtime/cache
cd $T
t0=$(date +%s)
nice -n 19 ionice -c3 $PY -B -s $T/code/build_eval_wf_b.py $T/code/plan_B.json __SHA_B__ > $T/builder_console.txt 2>&1
BRC=$?
echo "BUILDER rc=$BRC seconds=$(( $(date +%s) - t0 ))"
grep -E '^(P1_PASS|ACCESS_LINE|SCAN|CUT_TIE|LISTED|STOPPED|REFUSED|BUILD_DONE|Traceback)' $T/builder_console.txt | cut -c1-1500
RB=NONE
if [ $BRC -eq 0 ]; then
  nice -n 19 ionice -c3 $PY -B -s $T/code/readback_check.py $T/out $WL > $T/readback_console.txt 2>&1
  echo "READBACK rc=$?"
  cat $T/readback_console.txt
  RB=$T/readback_console.txt
fi
$PY -I -B $T/code/end_line.py $T $BRC $RB
echo "== access log"
sha256sum $T/INPUT_PROCESS_ACCESS.jsonl
cat $T/INPUT_PROCESS_ACCESS.jsonl
if [ $BRC -eq 0 ]; then
  echo "== outputs"
  sha256sum $T/out/0.h5 $T/out/file_list.pkl $T/out/record_digests.jsonl $T/out/build_receipt.json
  cat $T/out/build_receipt.json
fi
echo "== sizes"
du -sb $T $T/out 2>&1
df -B1 $E
echo "CLOCK_END $(date '+%F %T %z')"
