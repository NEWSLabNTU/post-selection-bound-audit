nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
set -euo pipefail
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2/local_r1
test ! -e cause_wait.sh
cat > cause_wait.sh <<'EOF_F'
# both double-precision cause checks of the slot order, one after the other, when GPU1 has room beside the seed-08 checks (seed 08 goes first).
# The programs, inputs, orders and rules are those of chain_local.sh; only the waiting differs.
set -u
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
G=$P/score_gates_r2
W=$G/local_r1
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
OS=f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6
say() { echo "$(date -Is) $*"; }
for s in 06 07; do
  case $s in
    06) PG=$P/tools/ledger_4090_r2.py; PS=6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e;;
    07) PG=$P/tools/ledger_4090_s07_pc.py; PS=9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79;;
  esac
  echo "$PS  $PG" | sha256sum -c --quiet || { say "program digest $s"; exit 6; }
  n=0
  until [ -e $G/b10_s$s/SUMMARY.json ] && [ "$(nvidia-smi -i $CARD --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 9216 ]; do
    n=$((n + 1)); [ $n -gt 720 ] && { say "cause $s: no room or no result in 6 h"; exit 4; }
    sleep 30
  done
  [ -e $G/cause_r1/cause_s$s ] && { say "cause $s exists already"; continue; }
  say "cause $s start after $n waits"
  ( cd $G/cause_r1 && env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$s PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=$CARD PYTHONPATH=$P/tools \
    $PY -B b10_float64.py run --program $PG --job $W/job_s$s.json --job-sha $(cat $W/job_s$s.sha) --orders $G/B10_ORDERS.json --orders-sha $OS --helpers $G/cause_r1 --b10 $G/b10_s$s --workers 6 --limit 0 --out $G/cause_r1/cause_s$s > $W/cause2_s$s.txt 2> $W/cause2_s$s.err )
  say "cause $s rc $?"
done
say CAUSE_END
EOF_F
echo '87b21caca35fa84939b189fed4578da09473faeb866b9b0a49c3f540d3eeacf3  cause_wait.sh' | sha256sum -c --quiet
ls ../cause_r1
setsid nohup bash cause_wait.sh > cause_wait.log 2>&1 < /dev/null &
echo "WAITER_PID $!"
sleep 5
cat cause_wait.log
echo START_DONE
