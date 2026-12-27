# profile of each pair on the CPU; a pair with an action above 0.1 mm goes to the double-precision test and its five criteria.  Window names stay here.
set -u
E=/d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/checks_off_missing
P=/d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/checks_off_missing/prod_r1
O=/d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/checks_off_missing/lab/eval_4090_checks_20261212
PY="bash /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/checks_off_missing/stub.sh"
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
cd $P/diag_64_s08_w2 || exit 2
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261008 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
one() {     # NAME SECOND_LEDGER SECOND_JOB SECOND_SHA FIXED
  test -f $P/log/checks_gpu1_s08_w2/cmp/$1.rc && [ "$(cat $P/log/checks_gpu1_s08_w2/cmp/$1.rc)" = 0 ] || { echo "$1 NOT_COMPARED"; return 1; }
  env $ENVV CUDA_VISIBLE_DEVICES= $PY -B gap_profile.py $O/gpu1_formal_off_s08 $O/$2 PROFILE_$1.json $1 > PROFILE_$1.out 2> PROFILE_$1.err || { echo "$1 PROFILE_FAILED"; return 1; }
  N=$($PY -B count_over.py PROFILE_$1.json) || return 1
  echo "$(date -Is) $1 above_0.1mm $N"
  [ "$N" -gt 0 ] || { echo "$1 NOTHING_OVER"; return 0; }
  for TRY in $(seq 1 1440); do
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u diag_float64_s08.py $P/jobs/checks_gpu1_s08_w2/gpu1_formal_off_s08.json 4411d39cc198e29681d0d68391eb662dffe52f106bf6574f4f13525a5bfc6e81 PROFILE_$1.json $(sha256sum PROFILE_$1.json | cut -d" " -f1) $P/$3 $4 DIAG64_$1.json $5 > DIAG_$1.$TRY.out 2> DIAG_$1.$TRY.err < /dev/null
    RC=$?
    [ $RC -eq 4 ] || break
    sleep 0
  done
  echo "$(date -Is) $1 DIAG_EXIT $RC try $TRY"
  [ $RC -eq 0 ] || return 1
  env $ENVV CUDA_VISIBLE_DEVICES= $PY -B judge_float64_r2.py DIAG64_$1.json --selftest > JUDGE_$1.out 2>&1
  RC=$?
  echo "$(date -Is) $1 JUDGE_EXIT $RC"
  return $RC
}
BAD=0
one K6b gpu1_cert_off_s08 jobs/checks_gpu1_s08_w2/gpu1_cert_off_s08.json e9bc3a149eda6c384e4ab3c10c7f8c70fdc3e69a0127b6759e899a7fc05eb017 40 || BAD=1
one K5 gpu1_formal_perm_s08 jobs/checks_gpu1_s08_w2/gpu1_formal_perm_s08.json 084886c660070d62a6b17dd3de03fe6bd516222fa2ec638f123c4e98096f997e 10 || BAD=1
one K6a gpu1_formal_batch64_s08 jobs/checks_gpu1_s08_w2/gpu1_formal_batch64_s08.json 47c44d70b5739c81b26209226edc47ecb1de6fb6ecbce44d3c7f56871f99f75d 10 || BAD=1
echo "$(date -Is) DIAG_ALL_END bad $BAD"
