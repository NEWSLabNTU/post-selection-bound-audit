nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
set -euo pipefail
# my own queue: the forwards of the neighbour test give way to the checks of seed 08.  The waiting forwards of run.sh are turned into a no-op by taking their
# output names; run2.sh does them one seed after the other, with fewer processes, and only when no check of seed 08 is waiting for card memory.
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
cd $G/near_r1
grep -q "forward 06 start" run.log && { echo "forwards already started"; exit 0; }
mkdir fwd_s06 fwd_s07
cat > run2.sh <<'EOF_R'
set -u
OS=f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
G=$P/score_gates_r2
W=$G/local_r1
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
cd $G/near_r1
quiet08() { # true when no check of seed 08 is waiting for memory: all done, or one is computing
  { [ -e $P/log/checks_gpu1_s08_w2/CHAIN_DONE ] && ! pgrep -u "$(id -u)" -f run_diag_s08.sh > /dev/null; } || pgrep -u "$(id -u)" -f 'ledger_4090_s08_pc.py worker' > /dev/null; }
for S in 06 07; do
  case $S in
    06) PG=$P/tools/ledger_4090_r2.py; PS=6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e;;
    07) PG=$P/tools/ledger_4090_s07_pc.py; PS=9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79;;
  esac
  echo "$PS  $PG" | sha256sum -c --quiet || { echo "program digest $S"; exit 6; }
  n=0
  until [ -e geo/SUMMARY.json ] && [ -e $G/cause_r1/cause_s$S/SUMMARY.json ] && quiet08 && [ "$(nvidia-smi -i $CARD --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 6656 ]; do
    n=$((n + 1)); [ $n -gt 2880 ] && { echo "$(date -Is) not run in 24 h"; exit 4; }; sleep 30; done
  echo "$(date -Is) forward $S start after $n waits"
  env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$S PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=$CARD PYTHONPATH=$P/tools \
    $PY -B neighbours.py forward --program $PG --job $W/job_s$S.json --job-sha $(cat $W/job_s$S.sha) --orders $G/B10_ORDERS.json --orders-sha $OS --helpers $G/cause_r1 --workers 4 --out f2_s$S --geometry geo/ROWS.json > f2_s$S.txt 2> f2_s$S.err
  echo "$(date -Is) forward $S rc $?"
  CUDA_VISIBLE_DEVICES= $PY -B neighbours.py judge --geometry geo/ROWS.json --forward f2_s$S/ROWS.json --cause $G/cause_r1/cause_s$S/ROWS.json --out J2_s$S.json > j2_s$S.txt 2> j2_s$S.err
  echo "$(date -Is) judge $S rc $?"
done
echo NEAR2_END
EOF_R
setsid nohup bash run2.sh > run2.log 2>&1 < /dev/null &
sleep 4
grep -v SELF run.log; cat run2.log; ls
echo START_DONE
