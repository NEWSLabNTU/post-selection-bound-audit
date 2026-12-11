nvidia-smi
set -eu
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
A=a1
ORIGIN=none
T=$R/tree_2
L=$R/launch_$A
OUT=$R/run_$A
date -u +%Y-%m-%dT%H:%M:%SZ
test -d "$T"
test ! -e "$L"
test ! -e "$OUT"
df -B1 /tmp3
AVAIL=$(df -B1 --output=avail /tmp3 | tail -1)
test "$AVAIL" -ge 107374182400
free -b
MEM=$(free -b | awk '/^Mem:/{print $7}')
test "$MEM" -ge 34359738368
if pgrep -f "entry_tp.py throughput"; then echo "ADMISSION_FAIL another throughput process"; exit 3; fi
CARD=$(nvidia-smi -i 1 --query-gpu=uuid,pci.bus_id,name,mig.mode.current --format=csv,noheader)
echo "CARD $CARD"
test "$CARD" = "GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, 00000001:01:00.0, NVIDIA A100-PCIE-40GB, Disabled"
USED=$(nvidia-smi -i 1 --query-gpu=memory.used --format=csv,noheader,nounits)
echo "USED_MIB $USED"
test "$USED" -le 64
APPS=$(nvidia-smi -i 1 --query-compute-apps=pid --format=csv,noheader)
echo "APPS [$APPS]"
test -z "$APPS"
/usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
import hashlib, json, sys
root = Path('/tmp3/thsxw_mtr_formal')
name = 'cl829-mtr-nuplan-s20261006-a0002'
job = root / 'control/cl829-mtr-nuplan-s20261006' / ('runner-' + name)
out = root / 'runs' / name
nas = Path('/home/thsxw/labdrive_home/mtr_formal/nuplan/20261006')
res, bad = {}, []
term = job / 'terminal.json'
if term.is_file():
    res['terminal'] = json.loads(term.read_bytes())
    if res['terminal'].get('rc') != 0:
        bad.append('terminal rc %r' % res['terminal'].get('rc'))
else:
    bad.append('terminal.json absent')
boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
for n in ('runner', 'training'):
    p = job / (n + '.json')
    if not p.is_file():
        bad.append(n + '.json absent')
        continue
    fact = json.loads(p.read_bytes())
    live = False
    try:
        st = Path('/proc', str(fact['pid']), 'stat').read_text().rsplit(')', 1)[1].split()
        live = st[0] != 'Z' and st[19] == fact['start_ticks'] and boot == fact['boot_id']
    except FileNotFoundError:
        pass
    res[n + '_pid'] = fact['pid']
    res[n + '_live'] = live
    if live:
        bad.append(n + ' process still live')
ends = sorted(out.glob('runs/*/run_end_record.json'))
res['end_record_paths'] = [str(p) for p in ends]
if len(ends) == 1:
    res['end_record'] = json.loads(ends[0].read_bytes())
    res['end_record_sha256'] = hashlib.sha256(ends[0].read_bytes()).hexdigest()
else:
    bad.append('run_end_record count %d' % len(ends))
lineage = out / 'RUN_LINEAGE.jsonl'
rows = []
for line in lineage.read_bytes().splitlines():
    try:
        row = json.loads(line)
    except ValueError:
        continue
    if row.get('kind') == 'checkpoint_complete':
        rows.append(row)
res['lineage_sha256'] = hashlib.sha256(lineage.read_bytes()).hexdigest()
epochs = [r['epoch'] for r in rows]
res['completed_epochs'] = len(epochs)
if epochs != list(range(1, 41)):
    bad.append('checkpoint_complete epochs are not 1..40: last %r' % epochs[-3:])
pubs = []
for r in rows:
    src = Path(r['checkpoint_path'])
    dst = nas / (src.name + '.replica')
    rec = [Path(str(src) + '.tensor_digests.json'), Path(str(dst) + '.tensor_digests.json')]
    shas = [hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None for p in rec]
    ok = src.is_file() and dst.is_file() and None not in shas and shas[0] == shas[1]
    pubs.append({'epoch': r['epoch'], 'ok': ok, 'receipt_sha256': shas[0]})
    if not ok:
        bad.append('publication epoch %s incomplete' % r['epoch'])
res['publications_ok'] = sum(1 for p in pubs if p['ok'])
if rows:
    last = rows[-1]
    src = Path(last['checkpoint_path'])
    res['epoch_last'] = {'lineage_row': last, 'source_bytes': src.stat().st_size if src.is_file() else None,
                         'replica': str(nas / (src.name + '.replica')), 'receipts': pubs[-1]}
print('ADM06 ' + json.dumps(res, sort_keys=True))
print('ADM06_BAD ' + json.dumps(bad))
sys.exit(1 if bad else 0)
PY
echo ADMISSION_PASS
mkdir -m 700 "$L"
cat > "$L/chain.sh" <<'CHAIN'
set -u
A=$1
ORIGIN=$2
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
T=$R/tree_2
L=$R/launch_$A
OUT=$R/run_$A
CTRL=/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006
RUN06=/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002
mkdir -p "$R/home" "$R/cache" "$R/tmp_$A"
EXTRA=""
HARD=2670
if [ "$ORIGIN" != "none" ]; then
  NOW=$(date +%s)
  HARD=$(( ${ORIGIN%.*} + 2655 - NOW ))
  EXTRA="--budget-origin-unix $ORIGIN"
fi
echo "HARD_LIMIT_S $HARD ORIGIN $ORIGIN"
if [ "$HARD" -lt 300 ]; then
  echo "NO_START remaining budget $HARD s"
  echo '{"started": false, "remaining_s": '"$HARD"'}' > "$L/CHAIN_DONE.json"
  exit 4
fi
cd "$T/label_free_entry/throughput"
date -u +%s.%N > "$L/t_start_unix"
timeout -k 15s "${HARD}s" env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe PYTHONHASHSEED=20261006 PYTHONPATH=/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet HOME=$R/home TMPDIR=$R/tmp_$A TMP=$R/tmp_$A TEMP=$R/tmp_$A XDG_CACHE_HOME=$R/cache XDG_CONFIG_HOME=$R/cache XDG_DATA_HOME=$R/cache MPLCONFIGDIR=$R/cache CUDA_CACHE_PATH=$R/cache TORCH_HOME=$R/cache TORCH_EXTENSIONS_DIR=$R/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled /home/thsxw/cl464/venv310/bin/python -B -u entry_tp.py throughput --mode real --seed 20261006 --input "$T/input/INPUT.json" --input-sha256 4a9446508a69fe5510b9c7dbcdf54873028ea064bd806f4cb1eeeb4329d8229e --out "$OUT" --plan "$T/plan/PLAN_TP_REAL.json" --plan-sha256 7fa5fb7dfe3979f5d92d5941a09d4f4cc643468f9dbe0fc47beba368ec549a55 --entry-dir /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry --formal-config "$CTRL/MTR_NUPLAN_S20261006_NAS_A0002.json" --formal-config-sha256 844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24 --lineage "$RUN06/RUN_LINEAGE.jsonl" --epoch 40 --require-epochs 40 --device cuda:0 --gpu-index 1 $EXTRA > "$L/tp.stdout" 2> "$L/tp.stderr"
RC=$?
date -u +%s.%N > "$L/t_exit_unix"
echo "$RC" > "$L/tp.rc"
echo "TP_RC $RC"
nvidia-smi -i 1 --query-gpu=timestamp,uuid,pci.bus_id,memory.used,utilization.gpu --format=csv > "$L/release_gpu.csv" 2>&1
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv > "$L/release_apps.csv" 2>&1
date -u +%s.%N > "$L/t_release_unix"
RB=none
if [ -f "$OUT/SUMMARY.json" ]; then
  timeout -k 15s 1800s env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES= PYTHONHASHSEED=20261006 PYTHONPATH=/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet HOME=$R/home TMPDIR=$R/tmp_$A TMP=$R/tmp_$A TEMP=$R/tmp_$A XDG_CACHE_HOME=$R/cache XDG_CONFIG_HOME=$R/cache XDG_DATA_HOME=$R/cache MPLCONFIGDIR=$R/cache CUDA_CACHE_PATH=$R/cache TORCH_HOME=$R/cache TORCH_EXTENSIONS_DIR=$R/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled /home/thsxw/cl464/venv310/bin/python -B -u readback_tp.py "$OUT" > "$L/readback.stdout" 2> "$L/readback.stderr"
  RB=$?
fi
date -u +%s.%N > "$L/t_readback_end_unix"
echo "READBACK_RC $RB"
echo '{"started": true, "tp_rc": '"$RC"', "readback_rc": "'"$RB"'"}' > "$L/CHAIN_DONE.json"
CHAIN
sha256sum "$L/chain.sh"
setsid nohup bash "$L/chain.sh" "$A" "$ORIGIN" > "$L/chain.log" 2>&1 < /dev/null &
echo "CHAIN_PID $!"
sleep 45
cat "$L/chain.log"
if [ -f "$OUT/EVENTS.jsonl" ]; then cut -c1-600 "$OUT/EVENTS.jsonl"; else echo "NO_EVENTS_YET"; fi
tail -c 2000 "$L/tp.stderr" || true
nvidia-smi -i 1 --query-gpu=memory.used,utilization.gpu --format=csv
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv
echo LAUNCH_SCRIPT_DONE
