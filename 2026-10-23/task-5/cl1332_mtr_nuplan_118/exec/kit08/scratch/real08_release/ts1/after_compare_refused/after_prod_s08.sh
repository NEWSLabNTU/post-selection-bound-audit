# after both read-backs of the production: full comparison (CPU), then the double-precision cause run (GPU1).  Once; both folders keep their results.
P=/d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/after_compare_refused/prod_r1
L=/d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/after_compare_refused/lab/ledgers_4090_20261212
PY="bash /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/after_compare_refused/stub.sh"
S=s08
exec 9> $P/cause_full_s08/AFTER.lock
true || { echo "another run is alive"; exit 9; }
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for I in $(seq 1 11520); do
  grep -q "prod_certificate_$S \(READBACK_EXIT\|NOT_READ_BACK\)" $P/log/prod_s08_gpu1/readback.log 2> /dev/null && break
  sleep 0
done
for K in prod_formal_$S prod_certificate_$S; do
  grep -q "$K READBACK_EXIT 0$" $P/log/prod_s08_gpu1/readback.log || { echo "$(date -Is) AFTER_END STOPPED: $K was not read back"; exit 1; }
done
cd $P/full_compare_s08 || exit 2
if [ ! -f FULL_formal_vs_certificate_$S.json ]; then
  echo "$(date -Is) full start"
  $PY -B full_compare_r2.py $L/prod_formal_$S $L/prod_certificate_$S formal_vs_certificate_$S FULL_formal_vs_certificate_$S.json 6 windows=2915 actions=2563170 labels_read=False > FULL.out 2>&1
  RC=$?
  echo "$(date -Is) FULL_EXIT $RC"
  [ $RC -eq 0 ] || { echo "$(date -Is) AFTER_END STOPPED: full comparison"; exit 1; }
fi
read -r LISTED CHANGED < <($PY -B listed_count.py FULL_formal_vs_certificate_$S.json | tr -d '\r')
echo "$(date -Is) listed above 1 mm $LISTED, Top-1 changes $CHANGED"
if [ "$LISTED" = 0 ] && [ "$CHANGED" = 0 ]; then echo "$(date -Is) AFTER_END NOTHING_TO_TEST"; exit 0; fi
cd $P/cause_full_s08 || exit 2
echo "$LISTED" > LISTED.txt
bash run.sh >> RUN.log 2>&1 < /dev/null
RC=$?
echo "$(date -Is) AFTER_END CAUSE_EXIT $RC"
exit $RC
