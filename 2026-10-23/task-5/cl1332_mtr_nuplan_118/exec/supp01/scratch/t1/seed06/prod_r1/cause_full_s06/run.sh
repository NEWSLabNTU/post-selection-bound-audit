# cause run over the full comparison, one seed on one card: plan (CPU), then the parts one after another (GPU), then merge and judge (CPU)
# A finished part is kept; the same command continues.  A file STOP_AFTER_PART in this folder ends the run between two parts.
set -u
E=D:/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/supp01/scratch/t1/seed06
P=$E/prod_r1
L=D:/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/supp01/scratch/toy2/ledgers
PY="bash D:/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/supp01/scratch/t1/seed06/prod_r1/cause_full_s06/fakepy.sh"
S=s06
CARD=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
PAUSE=1
cd $P/cause_full_$S || exit 2
exec 9> RUN.lock
true || { echo "another run of this folder is alive"; exit 9; }
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
end() { echo "$(date -Is) CAUSE_END $S $1"; exit "$2"; }
echo "$(date -Is) begin $S"
if [ ! -f PLAN.json ]; then
  env $ENVV CUDA_VISIBLE_DEVICES= nice -n 10 $PY -B plan_cause.py ../full_compare_$S/FULL_formal_vs_certificate_$S.json $L/prod_formal_$S $L/prod_certificate_$S . 2 65 120 > PLAN.out 2> PLAN.err < /dev/null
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
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u diag_full_$S.py $P/jobs/s06/formal.json ede07fddeef687dc210f2bcace2af7e7267ae1466512345c817e7dee3d62ce93 $NAME.json $SHA $P/jobs/s06/certificate.json a3296b0e3fb5d48f9b474f6a417c04c95f5bca7b35602954bed89ac568569ea0 DIAG64_$NAME.json $P/jobs/s06/card.json b6a0665b3a78285f8faa6afcd27c706b3e2582a11cbdee94d1ad076cdcd13e38 > $NAME.$N.out 2> $NAME.$N.err < /dev/null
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
