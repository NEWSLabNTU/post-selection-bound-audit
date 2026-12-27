import hashlib
from pathlib import Path
HERE = Path(__file__).resolve().parent
body = (HERE / 'order_cases.py').read_text(encoding='utf-8')
d = hashlib.sha256(body.encode('utf-8')).hexdigest()
s = r'''nvidia-smi --query-gpu=index,uuid,memory.free --format=csv,noheader
# label-free: 29 orders repeated, one action per forward, one process per seed; small job on the card that already runs the checks
set -uo pipefail
umask 077
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
G=$P/score_gates_r2
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
W=$G/local_r1
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
[ "$(nvidia-smi -i $CARD --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 6656 ] || { echo "card memory"; exit 4; }
mkdir $G/order_cases_r1 || exit 5
cd $G/order_cases_r1
cat > order_cases.py <<'EOF_T'
@BODY@EOF_T
cp $G/gate_evidence_mtr.py .
echo "@SHA@  order_cases.py" | sha256sum -c --quiet || exit 6
echo "15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5  gate_evidence_mtr.py" | sha256sum -c --quiet || exit 6
CUDA_VISIBLE_DEVICES= $PY -B order_cases.py selftest | tail -n 1
cat > run.sh <<'EOF_R'
cd "$1" || exit 1
P=$2; E=$3; G=$4; L=$5; W=$6; PY=$7; CARD=$8
one() {
  S=$1; PG=$2; PS=$3; CS=$4
  CUDA_VISIBLE_DEVICES= $PY -B order_cases.py spread --b10 $G/b10_s$S --near $G/near_r1/f2_s$S/ROWS.json --out SPREAD_s$S.json > spread_s$S.txt 2> spread_s$S.err
  echo "$PS  $PG" | sha256sum -c --quiet || return 6
  env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$S PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=$CARD PYTHONPATH=$P/tools \
    $PY -B order_cases.py cases --program $PG --job $W/job_s$S.json --job-sha $(cat $W/job_s$S.sha) --orders $G/B10_ORDERS.json --orders-sha f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6 --cert $L/prod_certificate_s$S --cert-sha $CS --b10 $G/b10_s$S --near $G/near_r1/f2_s$S/ROWS.json --out CASES_s$S.json > cases_s$S.txt 2> cases_s$S.err
  echo "$(date -Is) $S $(tail -n 1 cases_s$S.txt | cut -c1-900) $(tail -n 1 cases_s$S.err | cut -c1-300)"
}
one 06 $P/tools/ledger_4090_r2.py 6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e 9de87ca7cb457f57824ccbff4b8968b5d4ab95a049d72277c5783442cf2597c8 &
one 07 $P/tools/ledger_4090_s07_pc.py 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79 387ac43b8ed28530978189e33acb4234a73fedcf14514d1815921794c624ebcf &
wait
echo "$(date -Is) CASES_END"
EOF_R
setsid nohup bash run.sh $PWD $P $E $G $L $W $PY $CARD > run.log 2>&1 < /dev/null &
for i in $(seq 1 45); do sleep 1; grep -q CASES_END run.log && break; done
cat run.log; cut -c1-1500 spread_s06.txt spread_s07.txt
echo START_END
'''.replace('@BODY@', body).replace('@SHA@', d)
out = HERE / 'remote/START_ORDER_CASES_r1.sh'
out.open('x', encoding='utf-8', newline='\n').write(s)
print(hashlib.sha256(s.encode()).hexdigest(), out.name)
