# profile of each pair on the CPU; a pair with an action above 0.1 mm goes to the double-precision test and its five criteria.  Window names stay here.
set -u
E=/home/thsxw/mtr_eval_118_20261212
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
cd $P/diag_64_s07_w2 || exit 2
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
one() {     # NAME SECOND_LEDGER SECOND_JOB SECOND_SHA FIXED
  test -f $P/log/checks_gpu1_s07_w2/cmp/$1.rc && [ "$(cat $P/log/checks_gpu1_s07_w2/cmp/$1.rc)" = 0 ] || { echo "$1 NOT_COMPARED"; return 1; }
  env $ENVV CUDA_VISIBLE_DEVICES= nice -n 10 $PY -B gap_profile.py $O/gpu1_formal_off_s07 $O/$2 PROFILE_$1.json $1 > PROFILE_$1.out 2> PROFILE_$1.err || { echo "$1 PROFILE_FAILED"; return 1; }
  N=$($PY -B count_over.py PROFILE_$1.json) || return 1
  echo "$(date -Is) $1 above_0.1mm $N"
  [ "$N" -gt 0 ] || { echo "$1 NOTHING_OVER"; return 0; }
  for TRY in $(seq 1 1440); do
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u diag_float64_s07.py $P/jobs/checks_gpu1_s07_w2/gpu1_formal_off_s07.json 3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f PROFILE_$1.json $(sha256sum PROFILE_$1.json | cut -d" " -f1) $P/$3 $4 DIAG64_$1.json $5 > DIAG_$1.$TRY.out 2> DIAG_$1.$TRY.err < /dev/null
    RC=$?
    [ $RC -eq 4 ] || break
    sleep 60
  done
  echo "$(date -Is) $1 DIAG_EXIT $RC try $TRY"
  [ $RC -eq 0 ] || return 1
  env $ENVV CUDA_VISIBLE_DEVICES= $PY -B judge_float64_r2.py DIAG64_$1.json --selftest > JUDGE_$1.out 2>&1
  RC=$?
  echo "$(date -Is) $1 JUDGE_EXIT $RC"
  return $RC
}
BAD=0
one K6b gpu1_cert_off_s07 jobs/checks_gpu1_s07/gpu1_cert_off_s07.json 25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276 40 || BAD=1
one K5 gpu1_formal_perm_s07 jobs/checks_gpu1_s07_w2/gpu1_formal_perm_s07.json 2b814a72213d4e429b22df1e21e6b23f1fd4297470787b9c76ab8dd284dae9c5 10 || BAD=1
one K6a gpu1_formal_batch64_s07 jobs/checks_gpu1_s07/gpu1_formal_batch64_s07.json c1e65d2c7ac88c0fba6d6e018d7562a4e42c2e522ed6963a99e5f2853140f29f 10 || BAD=1
echo "$(date -Is) DIAG_ALL_END bad $BAD"
