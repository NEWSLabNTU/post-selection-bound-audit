# The same accepted programs, seed-07 slot-order check and both cause checks, with the two checkpoints read from this machine's own disk.
# Only the path of the weights differs; the weights digest is checked by formal_model_118.build in every worker.
set -u
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
W=$(cd "$(dirname "$0")" && pwd)
G=$(dirname "$W")
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
OS=f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6
say() { echo "$(date -Is) $*"; }
bind() {
  J=$W/job_s$1.json; JS=$(cat $W/job_s$1.sha)
  case $1 in
    06) PG=$P/tools/ledger_4090_r2.py; PS=6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e; C=9de87ca7cb457f57824ccbff4b8968b5d4ab95a049d72277c5783442cf2597c8;;
    07) PG=$P/tools/ledger_4090_s07_pc.py; PS=9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79; C=387ac43b8ed28530978189e33acb4234a73fedcf14514d1815921794c624ebcf;;
  esac
  echo "$PS  $PG" | sha256sum -c --quiet
}
envv() { echo "CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=$CARD"; }
free() { nvidia-smi -i $CARD --query-gpu=memory.free --format=csv,noheader,nounits; }
cause() {
  n=0; until [ -e $G/b10_s$1/SUMMARY.json ]; do sleep 1; n=$((n + 1)); [ $n -gt 5400 ] && { say "no slot-order result for $1 in 90 min"; return 5; }; done
  F=$(free); [ "$F" -lt 9216 ] && { say "cause $1 not started: card free $F MiB"; return 4; }
  bind $1 || return 6
  say "cause $1 start, card free $F MiB"
  cd $G/cause_r1 && env $(envv $1) PYTHONPATH=$P/tools $PY -B b10_float64.py run --program $PG --job $J --job-sha $JS --orders $G/B10_ORDERS.json --orders-sha $OS --helpers $G/cause_r1 --b10 $G/b10_s$1 \
    --workers 6 --limit 0 --out $G/cause_r1/cause_s$1 > $W/cause_s$1.txt 2> $W/cause_s$1.err
  say "cause $1 rc $?"
}
F=$(free); say "card free $F MiB"
[ "$F" -lt 14336 ] && { say "not started"; exit 4; }
( bind 07 && cd $G && env $(envv 07) $PY -B gate_evidence_mtr.py b10 --program $PG --job $J --job-sha $JS --orders B10_ORDERS.json --orders-sha $OS --cert $L/prod_certificate_s07 --cert-sha $C \
    --workers 5 --limit 0 --out $G/b10_s07 > $W/b10_s07.txt 2> $W/b10_s07.err; say "b10 07 rc $?" ) & A=$!
cause 06 & B=$!
wait $A
cause 07
wait $B
say LOCAL_END
