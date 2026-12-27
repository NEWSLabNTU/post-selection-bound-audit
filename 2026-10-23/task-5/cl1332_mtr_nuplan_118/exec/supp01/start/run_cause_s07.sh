# cause run over the full comparison, one seed on one card: plan (CPU), then the parts one after another (GPU), then merge and judge (CPU)
# A finished part is kept; the same command continues.  A file STOP_AFTER_PART in this folder ends the run between two parts.
set -u
E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
S=s07
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
PAUSE=60
cd $P/cause_full_$S || exit 2
exec 9> RUN.lock
flock -n 9 || { echo "another run of this folder is alive"; exit 9; }
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
end() { echo "$(date -Is) CAUSE_END $S $1"; exit "$2"; }
echo "$(date -Is) begin $S"
if [ ! -f PLAN.json ]; then
  env $ENVV CUDA_VISIBLE_DEVICES= nice -n 10 $PY -B plan_cause.py ../full_compare_$S/FULL_formal_vs_certificate_$S.json $L/prod_formal_$S $L/prod_certificate_$S . 5 2475 1500 > PLAN.out 2> PLAN.err < /dev/null
  RC=$?
  echo "$(date -Is) plan exit $RC"
  [ $RC -eq 0 ] || end "STOPPED: plan exit $RC" 1
fi
while read -r NAME SHA LISTED NEAR EST; do
  [ -f DIAG64_$NAME.json ] && continue
  [ -e STOP_AFTER_PART ] && end "PAUSED before $NAME" 3
  WAITS=0; FAILS=0
  while :; do
    N=$(ls $NAME.*.out 2> /dev/null | wc -l)
    [ $WAITS -eq 0 ] && echo "$(date -Is) $NAME try $N listed $LISTED companions $NEAR estimate $EST s"
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u diag_full_$S.py $P/jobs/prod_s07_gpu1/prod_formal_s07.json 50e1d4a540c62f3efedb7b61d405c7c508af8a1dde0666dd649c1e49900ed363 $NAME.json $SHA $P/jobs/prod_s07_gpu1/prod_certificate_s07.json 954689da35c6b21d8a906576afb8ad49fa3d57a058928d5ee5c50ca7b35cdcf2 DIAG64_$NAME.json $P/jobs/checks_gpu1_s07_w2/gpu1_formal_off_s07.json 3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f > $NAME.$N.out 2> $NAME.$N.err < /dev/null
    RC=$?
    if [ $RC -eq 4 ] && [ $WAITS -lt 1440 ]; then WAITS=$((WAITS+1)); [ -e STOP_AFTER_PART ] && end "PAUSED before $NAME" 3; sleep $PAUSE; continue; fi
    if [ $RC -ne 0 ] && [ $RC -ne 4 ] && [ $FAILS -lt 3 ]; then FAILS=$((FAILS+1)); echo "$(date -Is) $NAME exit $RC, once more"; sleep $PAUSE; continue; fi
    break
  done
  echo "$(date -Is) $NAME exit $RC waits $WAITS failures $FAILS"
  [ $RC -eq 0 ] || end "STOPPED: $NAME exit $RC" 1
done < ORDER.txt
[ -f DIAG64_FULL.json ] || env $ENVV CUDA_VISIBLE_DEVICES= $PY -B merge_cause.py . > MERGE.out 2>&1 || end 'STOPPED: merge' 1
env $ENVV CUDA_VISIBLE_DEVICES= $PY -B judge_float64_r2.py DIAG64_FULL.json --selftest > JUDGE_FULL.out 2>&1
RC=$?
end "JUDGE_EXIT $RC" $RC
