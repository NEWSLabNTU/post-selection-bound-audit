set -u
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
W=$(cd "$(dirname "$0")" && pwd)
G=$(dirname "$W")
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
OS=f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6
cd "$W"
say() { echo "$(date -Is) $*"; }
one() {
  case $1 in
    06) PG=$P/tools/ledger_4090_r2.py; J=$P/jobs/checks_gpu1/gpu1_cert_off_s06.json; JS=caceea624ada5202ac048efac40a7f6bab20d540462d265af012f635a471cdd8;;
    07) PG=$P/tools/ledger_4090_s07_pc.py; J=$P/jobs/checks_gpu1_s07/gpu1_cert_off_s07.json; JS=25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276;;
  esac
  env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$P/tools CUDA_VISIBLE_DEVICES=$CARD \
    $PY -B b10_float64.py run --program $PG --job $J --job-sha $JS --orders $G/B10_ORDERS.json --orders-sha $OS --helpers $W --b10 $G/b10_s$1 --workers $2 --limit $3 --out $4 > $4.out 2> $4.err
}
for s in 06 07; do
  until [ -e $G/b10_s$s/SUMMARY.json ]; do
    if grep -q "b10 $s \(not started\|rc 1\)" $G/chain.log || grep -q CHAIN_END $G/chain.log; then say "no B10 result for $s, stop"; exit 3; fi
    sleep 10
  done
  FREE=$(nvidia-smi -i $CARD --query-gpu=memory.free --format=csv,noheader,nounits)
  if [ "$FREE" -lt 9216 ]; then say "cause $s not started: card free $FREE MiB"; exit 4; fi
  say "cause $s start, card free $FREE MiB"
  one $s 6 0 cause_s$s
  say "cause $s rc $? $(tail -n 1 cause_s$s.out | cut -c1-1500) $(tail -n 2 cause_s$s.err)"
done
say CAUSE_END
