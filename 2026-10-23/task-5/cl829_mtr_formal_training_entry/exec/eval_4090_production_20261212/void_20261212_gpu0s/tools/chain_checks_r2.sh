# usage: bash chain_checks_r2.sh SET   (SET = checks_gpu1 | checks_gpu0s).  Runs the jobs of jobs/SET/ORDER.txt one after another on that card,
# and each comparison of PAIRS.txt as soon as both ledgers exist.  Shared card: the ledger program checks the free memory.  Supersedes chain_checks.sh.
set -u
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
SET=$1
L=$P/log/$SET
case $SET in
 checks_gpu1) CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8;;
 checks_gpu0s) CARD=GPU-24d17003-cd42-7adc-fa80-2da689e6f151;;
 *) echo "unknown set"; exit 2;;
esac
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
cd "$P"
mkdir -p "$L/cmp" "$P/ctl" "$P/spool" "$O"
compare() {
  while read -r NAME KIND A B; do
    test -e "$L/cmp/$NAME.rc" && continue
    test -f "$O/$A/LEDGER.jsonl" || continue
    if [ "$KIND" = pair ]; then
      test -f "$O/$B/LEDGER.jsonl" || continue
      env $ENVV CUDA_VISIBLE_DEVICES= $PY -B tools/compare_ledgers.py pair "$O/$A" "$O/$B" "$L/cmp/$NAME.json" "$NAME" > "$L/cmp/$NAME.out" 2> "$L/cmp/$NAME.err"
    else
      env $ENVV CUDA_VISIBLE_DEVICES= $PY -B tools/compare_ledgers.py originals "$O/$A" "$L/cmp/$NAME.json" "$NAME" > "$L/cmp/$NAME.out" 2> "$L/cmp/$NAME.err"
    fi
    echo $? > "$L/cmp/$NAME.rc"
    echo "$(date -Is) compare $NAME rc $(cat "$L/cmp/$NAME.rc")"
  done < "$P/jobs/$SET/PAIRS.txt"
}
while read -r JOB SHA; do
  RC=4
  for TRY in 1 2 3 4 5 6; do
    echo "$(date -Is) start $JOB try $TRY"
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u tools/ledger_4090_r4.py supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA" >> "$L/$JOB.out" 2>> "$L/$JOB.err" < /dev/null
    RC=$?
    test $RC -eq 4 || break
    sleep 10
  done
  echo "$RC" > "$L/$JOB.rc"
  echo "$(date -Is) end $JOB rc $RC"
  if [ $RC -eq 4 ]; then echo "too little free memory, chain ends"; break; fi
  compare
done < "$P/jobs/$SET/ORDER.txt"
compare
nvidia-smi -i $CARD --query-gpu=memory.used --format=csv,noheader
date -Is > "$L/CHAIN_DONE"
