nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# label-free: local copies of the two checkpoints (digest checked), then the seed-07 slot-order check and both cause checks
set -euo pipefail
umask 077
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
G=$P/score_gates_r2
W=$G/local_r1
PY=/home/thsxw/cl820/cl823/venv/bin/python
date -Is
[ "$(hostname)" = newslab-118-server ]
test ! -e $W
mkdir $W
cd $W
df -B1 --output=avail $W | tail -n 1
cat > prep_local.py <<'EOF_F'
"""Copy one checkpoint to the local disk in parallel pieces, check its digest, and write a weights file and a job file that differ from the bound ones only in paths.
usage: python -B prep_local.py SEED2 JOB JOB_SHA DIR"""
import hashlib
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def need(c, m):
    if not c:
        raise SystemExit('REFUSED: ' + m)


s, job_path, job_sha, d = sys.argv[1], Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
raw = job_path.read_bytes()
need(hashlib.sha256(raw).hexdigest() == job_sha, 'job digest')
job = json.loads(raw)
spec = json.loads(Path(job['lineage']).read_bytes())
need(spec['weights_sha256'] == job['checkpoint_sha256'], 'weights digest of the job')
src, dst, t = spec['weights'], d / ('w%s.ckpt' % s), time.time()
size, part = os.stat(src).st_size, 4 << 20
with open(dst, 'xb') as f:
    f.truncate(size)


def piece(at):
    end = min(size, at + part)
    with open(src, 'rb') as r, open(dst, 'r+b') as w:
        r.seek(at)
        w.seek(at)
        while at < end:
            b = r.read(min(1 << 20, end - at))
            need(b, 'short read')
            w.write(b)
            at += len(b)


with ThreadPoolExecutor(16) as ex:
    list(ex.map(piece, range(0, size, part)))
h = hashlib.sha256()
with open(dst, 'rb') as f:
    for b in iter(lambda: f.read(1 << 22), b''):
        h.update(b)
need(h.hexdigest() == spec['weights_sha256'] and dst.stat().st_size == size, 'local copy differs')
spec_out, job_out = d / ('WEIGHTS_%s.json' % s), d / ('job_s%s.json' % s)
spec_out.write_bytes((json.dumps(dict(spec, weights=str(dst)), sort_keys=True, indent=1) + '\n').encode())
text = (json.dumps(dict(job, lineage=str(spec_out)), sort_keys=True, indent=1) + '\n').encode()
job_out.write_bytes(text)
(d / ('job_s%s.sha' % s)).write_bytes((hashlib.sha256(text).hexdigest() + '\n').encode())
print('LOCAL', s, size, h.hexdigest(), 'seconds', round(time.time() - t, 1), 'job', hashlib.sha256(text).hexdigest(), flush=True)
EOF_F
cat > chain_local.sh <<'EOF_F'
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
EOF_F
cat > SUMS.sha256 <<'EOF_S'
f9065f863b82bab5e7e457bfcc1dd66e74fb141859596e3e6b1d756af3b82de1  prep_local.py
222408563792f6b6d877186d61b8564c48ca265e31f63175d6f2da5fb0b020f3  chain_local.sh
EOF_S
sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK
$PY -B prep_local.py 07 $P/jobs/checks_gpu1_s07/gpu1_cert_off_s07.json 25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276 $W &
A=$!
$PY -B prep_local.py 06 $P/jobs/checks_gpu1/gpu1_cert_off_s06.json caceea624ada5202ac048efac40a7f6bab20d540462d265af012f635a471cdd8 $W
wait $A
setsid nohup nice -n 15 bash $W/chain_local.sh > $W/chain.log 2>&1 < /dev/null &
echo "CHAIN_PID $!"
sleep 5
cat $W/chain.log
date -Is
echo START_DONE
