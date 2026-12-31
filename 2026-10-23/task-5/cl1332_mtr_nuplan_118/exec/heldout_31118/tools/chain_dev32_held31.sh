set -u
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
PAUSE=60
SET=$1
CARD=$2
L=$P/log/$SET
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
cd "$P" || exit 2
while read -r JOB SHA SEED MIB SECOND; do
  WAITS=0
  FAILS=0
  while :; do
    echo "$(date -Is) start $JOB waits $WAITS failures $FAILS second_card_mib $SECOND"
    env $ENVV PYTHONHASHSEED=$SEED CUDA_VISIBLE_DEVICES=$CARD $PY -B -u tools/ledger_4090_held31.py supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA" --gpu-increment-mib "$MIB" --second-increment-mib "$SECOND" >> "$L/$JOB.out" 2>> "$L/$JOB.err" < /dev/null
    RC=$?
    if [ $RC -eq 4 ] && [ $WAITS -lt 1440 ]; then WAITS=$((WAITS+1)); sleep $PAUSE; continue; fi
    if [ $RC -eq 3 ] && [ $FAILS -lt 2 ]; then FAILS=$((FAILS+1)); SECOND=0; sleep 10; continue; fi
    break
  done
  echo "$RC" > "$L/$JOB.rc"
  echo "$(date -Is) end $JOB rc $RC"
  if [ $RC -ne 0 ]; then echo "$(date -Is) CHAIN_STOPPED at $JOB"; exit 1; fi
  "$PY" -IB - "$P/jobs/$SET/$JOB.json" "${JOB: -2}" <<'BYTE32' || exit 1
import json,sys,subprocess
from pathlib import Path
j=json.loads(Path(sys.argv[1]).read_bytes())
out=Path(j['out'])
orig=out.parents[1]/'ledgers_4090_20261212'/('prod_formal_s'+sys.argv[2])
rows=[json.loads(s) for s in (out/'LEDGER.jsonl').read_bytes().splitlines()]
baseline=[json.loads(s) for s in (orig/'LEDGER.jsonl').read_bytes().splitlines()]
if len(rows)!=32: raise SystemExit('STOP count')
for i,w in zip(j['selection'],rows):
    o=baseline[i]
    if w['window_id']!=o['window_id'] or subprocess.call(['cmp','-s',str(out/w['file']),str(orig/o['file'])])!=0:
        raise SystemExit('STOP byte comparison s'+sys.argv[2]+' index '+str(i))
print('DEV32_BYTE_EQUAL',j['seed'],len(rows),sum(w['n_actions'] for w in rows),flush=True)
BYTE32
done < "$P/jobs/$SET/ORDER.txt"
echo "$(date -Is) CHAIN_COMPLETE"
