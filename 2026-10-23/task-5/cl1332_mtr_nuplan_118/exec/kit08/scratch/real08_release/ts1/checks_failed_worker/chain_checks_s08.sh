# usage: bash chain_checks.sh SET   (SET = checks_gpu1 | checks_gpu0).  Runs the jobs of jobs/SET/ORDER.txt one after another on that card,
# and each comparison of PAIRS.txt as soon as both ledgers exist.  Starts nothing on a card that has another process.
set -u
P=/d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/checks_failed_worker/prod_r1
E=/d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/checks_failed_worker
O=/d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/checks_failed_worker/lab/eval_4090_checks_20261212
PY="bash /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/checks_failed_worker/stub.sh"
SET=$1
L=$P/log/$SET
case $SET in
 checks_gpu1_s08_w2) CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8;;
 checks_gpu0_s08_w2) CARD=GPU-24d17003-cd42-7adc-fa80-2da689e6f151;;
 *) echo "unknown set"; exit 2;;
esac
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261008 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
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
while read -r JOB SHA MIB; do
  RC=4
  for TRY in $(seq 1 1440); do      # one reading a minute, at most a day
    if [ $TRY -eq 1 ] || [ $((TRY % 30)) -eq 0 ]; then echo "$(date -Is) start $JOB try $TRY"; fi
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u tools/ledger_4090_s08_pc.py supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA" --gpu-increment-mib "$MIB" >> "$L/$JOB.out" 2>> "$L/$JOB.err" < /dev/null
    RC=$?
    test $RC -eq 4 || break
    sleep 0
  done
  echo "$RC" > "$L/$JOB.rc"
  echo "$(date -Is) end $JOB rc $RC"
  if [ $RC -eq 4 ]; then echo "card busy, chain ends"; break; fi
  compare
done < "$P/jobs/$SET/ORDER.txt"
if [ "$SET" = checks_gpu0_s08_w2 ]; then           # the two-card control needs the same two ledgers from GPU1
  for I in $(seq 1 1440); do
    if [ -f $O/gpu1_formal_off_s08/LEDGER.jsonl ] && [ -f $O/gpu1_cert_off_s08/LEDGER.jsonl ]; then break; fi
    [ -f $P/log/checks_gpu1_s08_w2/CHAIN_DONE ] && break
    sleep 0
  done
fi
compare
if [ "$SET" = checks_gpu0_s08_w2 ]; then
  env $ENVV CUDA_VISIBLE_DEVICES= $PY -B tools/judge_k4.py $L/cmp/K4f.json $L/cmp/K4c.json $L/K4_PASS.txt > $L/K4_JUDGE.out 2>&1
  RC=$?
  echo "$(date -Is) K4_JUDGE_EXIT $RC"
fi
nvidia-smi -i $CARD --query-gpu=memory.used --format=csv,noheader
date -Is > "$L/CHAIN_DONE"
