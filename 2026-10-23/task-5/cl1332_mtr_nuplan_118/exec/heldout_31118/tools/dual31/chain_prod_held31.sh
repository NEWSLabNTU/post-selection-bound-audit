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
# Continue the same tmux pane once, after the original 06 close and before opening 07.
tmux set-hook -pu -t "$TMUX_PANE" pane-died || exit 2
tmux set-option -pu -t "$TMUX_PANE" remain-on-exit || exit 2
[ "$(cat "$L/held31_certificate_s06.rc")" = 0 ] &&
  grep -q '^CLOSED held31_certificate_s06 4817 4975485 ' "$L/chain.log" || exit 2
echo "$(date -Is) RESUME held31_certificate_s07 held31_certificate_s08 dual"
while read -r JOB SHA CORE MIB SECOND; do
  case "$JOB" in
    held31_certificate_s07) [ -f "$P/K407_F01/receipt.json" ] && [ -f "$P/K407_C01/receipt.json" ] || exit 2 ;;
    held31_certificate_s08) [ -f "$P/log/checks_gpu0_s08_w2/K4_PASS.txt" ] || exit 2 ;;
    *) exit 2 ;;
  esac
  WAITS=0
  FAILS=0
  while :; do
    echo "$(date -Is) start $JOB waits $WAITS failures $FAILS second_card_mib $SECOND"
    env $ENVV PYTHONHASHSEED=202610${JOB: -2} CUDA_VISIBLE_DEVICES=$CARD $PY -B -u tools/dual31/ledger_4090_held31.py supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA" --gpu-increment-mib "$MIB" --second-increment-mib "$SECOND" >> "$L/$JOB.out" 2>> "$L/$JOB.err" < /dev/null
    RC=$?
    if [ $RC -eq 4 ]; then WAITS=$((WAITS+1)); sleep $PAUSE; continue; fi
    if [ $RC -eq 3 ] && grep -Eiq 'checkpoint|digest|input identity|action count|weights.*sha' "$P/ctl/$JOB"/worker_*.err; then break; fi
    if [ $RC -eq 3 ] && [ $FAILS -lt 2 ]; then FAILS=$((FAILS+1)); sleep 10; continue; fi
    break
  done
  echo "$RC" > "$L/$JOB.rc"
  echo "$(date -Is) end $JOB rc $RC"
  if [ $RC -ne 0 ]; then echo "$(date -Is) CHAIN_STOPPED at $JOB"; exit 1; fi
  "$PY" -IB - "jobs/$SET/$JOB.json" <<'CLOSE_LEDGER' || exit 1
import hashlib,json,sys
from pathlib import Path
j=json.loads(Path(sys.argv[1]).read_bytes())
out=Path(j['out'])
meta=json.loads((out/'RESULT.json').read_bytes())
header=(out/'HEADER.json').read_bytes()
lines=(out/'LEDGER.jsonl').read_bytes()
d=hashlib.sha256(lines).hexdigest()
if d!=meta['ledger_jsonl_sha256'] or hashlib.sha256(header).hexdigest()!=meta['header_sha256'] or json.loads(header)['ledger_jsonl_sha256']!=d:
    raise SystemExit('STOP digest')
windows=Path(j['windows_jsonl']).read_bytes()
if hashlib.sha256(windows).hexdigest()!=j['windows_jsonl_sha256']: raise SystemExit('STOP input digest')
ref=[json.loads(s) for s in windows.splitlines()]
rows=[json.loads(s) for s in lines.splitlines()]
if not len(rows)==len(ref)==meta['written']==4817: raise SystemExit('STOP count')
for w,r in zip(ref,rows):
    if w['window_id']!=r['window_id'] or 1+(w['n_slots']-1)*(1+w['n_candidates'])!=r['n_actions']: raise SystemExit('STOP action count or key')
if sum(w['n_actions'] for w in rows)!=meta['actions']: raise SystemExit('STOP actions')
print('CLOSED',j['name'],len(rows),meta['actions'],d,meta['header_sha256'],meta['seconds'],flush=True)
CLOSE_LEDGER
done < "$P/jobs/$SET/ORDER.dual31.txt"
echo "$(date -Is) CHAIN_COMPLETE"
