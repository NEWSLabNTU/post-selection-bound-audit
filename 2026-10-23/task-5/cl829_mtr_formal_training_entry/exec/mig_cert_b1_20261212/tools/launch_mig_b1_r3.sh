nvidia-smi
# b1 r3 = r2 with mig_cert_r3.py, PLAN_MIG_B1_R3.json and compare_mig_r3.py (supplement CL1017-19 section 1).
# b1 r2 (see launch_mig_b1.sh for the derivation from 26faf563): tree_b1_r2 and mig_cert_r2.py; waits up to 60 s for GPU0
# memory to fall to 64 MiB after Wayformer WOMD 07 exits; the admission no longer reads the NAS (the checkpoint is checked
# against the lineage by the program itself).
# as b1: device = the GPU0 MIG 7g.40gb instance; program = mig_cert_r2.py supervise (own GPU limit 900 s from the first
# CUDA init to the last worker exit; outer timeout 2520 s covers the CPU model build); compare step after release.
set -eu
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
B=$R/tree_b1_r3
R4=$R/tree_4/label_free_entry/throughput
L=$R/launch_b1
OUT=$R/run_b1
GPU0=GPU-d675772b-2b14-5155-8855-14786b425f58
MIG=MIG-1f985427-c4d5-5325-8248-9d6294931ce8
date -u +%Y-%m-%dT%H:%M:%SZ
test -d "$B"
test -d "$R4"
test ! -e "$L"
test ! -e "$OUT"
AVAIL=$(df -B1 --output=avail /tmp3 | tail -1)
echo "TMP3_AVAIL $AVAIL"
test "$AVAIL" -ge 107374182400
MEM=$(free -b | awk '/^Mem:/{print $7}')
echo "MEM_AVAIL $MEM"
test "$MEM" -ge 68719476736
if pgrep -f "entry_tp.py throughput|mig_cert_r3.py supervise|mig_cert_r2.py supervise|mig_cert.py supervise"; then echo "ADMISSION_FAIL another measurement process"; exit 3; fi
nvidia-smi -L | grep -F "MIG 7g.40gb     Device  0: (UUID: $MIG)"
for k in 1 2 3 4 5 6 7 8 9 10 11 12 13; do
  USED=$(nvidia-smi -i $GPU0 --query-gpu=memory.used --format=csv,noheader,nounits)
  echo "GPU0_USED_MIB $USED try $k"
  if [ "$USED" -le 64 ]; then break; fi
  if [ "$k" -eq 13 ]; then echo "ADMISSION_FAIL GPU0 memory stays above 64 MiB"; exit 1; fi
  sleep 5
done
APPS=$(nvidia-smi -i $GPU0 --query-compute-apps=pid --format=csv,noheader)
echo "GPU0_APPS [$APPS]"
test -z "$APPS"
/usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
import hashlib, json, sys
root = Path('/tmp3/thsxw_mtr_formal')
name = 'cl829-mtr-nuplan-s20261006-a0002'
job = root / 'control/cl829-mtr-nuplan-s20261006' / ('runner-' + name)
out = root / 'runs' / name
res, bad = {}, []
term = job / 'terminal.json'
if term.is_file():
    res['terminal'] = json.loads(term.read_bytes())
    if res['terminal'].get('rc') != 0:
        bad.append('terminal rc %r' % res['terminal'].get('rc'))
else:
    bad.append('terminal.json absent')
ends = sorted(out.glob('runs/*/run_end_record.json'))
if len(ends) == 1:
    res['end_record_sha256'] = hashlib.sha256(ends[0].read_bytes()).hexdigest()
else:
    bad.append('run_end_record count %d' % len(ends))
rows = []
for line in (out / 'RUN_LINEAGE.jsonl').read_bytes().splitlines():
    try:
        row = json.loads(line)
    except ValueError:
        continue
    if row.get('kind') == 'checkpoint_complete':
        rows.append(row)
epochs = [r['epoch'] for r in rows]
if epochs != list(range(1, 41)):
    bad.append('checkpoint_complete epochs are not 1..40: last %r' % epochs[-3:])
src = Path(rows[-1]['checkpoint_path']) if rows else Path('/nonexistent')
rec = [Path(str(src) + '.tensor_digests.json')]
shas = [hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None for p in rec]
res['epoch40_source_receipt'] = shas
if not src.is_file() or None in shas:
    bad.append('epoch 40 checkpoint or its receipts incomplete')
print('ADM06B ' + json.dumps(res, sort_keys=True))
print('ADM06B_BAD ' + json.dumps(bad))
sys.exit(1 if bad else 0)
PY
echo ADMISSION_PASS
mkdir -m 700 "$L"
cat > "$L/chain.sh" <<'CHAIN'
set -u
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
B=$R/tree_b1_r3
R4=$R/tree_4/label_free_entry/throughput
L=$R/launch_b1
OUT=$R/run_b1
GPU0=GPU-d675772b-2b14-5155-8855-14786b425f58
MIG=MIG-1f985427-c4d5-5325-8248-9d6294931ce8
CTRL=/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006
RUN06=/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002
mkdir -p "$R/home" "$R/cache" "$R/tmp_b1"
E="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTHONPATH=/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet HOME=$R/home TMPDIR=$R/tmp_b1 TMP=$R/tmp_b1 TEMP=$R/tmp_b1 XDG_CACHE_HOME=$R/cache XDG_CONFIG_HOME=$R/cache XDG_DATA_HOME=$R/cache MPLCONFIGDIR=$R/cache CUDA_CACHE_PATH=$R/cache TORCH_HOME=$R/cache TORCH_EXTENSIONS_DIR=$R/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled"
PY=/home/thsxw/cl464/venv310/bin/python
cd "$B"
date -u +%s.%N > "$L/t_start_unix"
timeout -k 15s 2520s env $E CUDA_VISIBLE_DEVICES=$MIG $PY -B -u "$B/mig_cert_r3.py" supervise --mode real --seed 20261006 --plan "$B/PLAN_MIG_B1_R3.json" --plan-sha256 c0ea25524661ea734e622cb56ed01872b75e5f5b68aa75824b381a1615fabe9c --r4-dir "$R4" --input "$R/tree_4/input/INPUT.json" --input-sha256 4a9446508a69fe5510b9c7dbcdf54873028ea064bd806f4cb1eeeb4329d8229e --out "$OUT" --entry-dir /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry --formal-config "$CTRL/MTR_NUPLAN_S20261006_NAS_A0002.json" --formal-config-sha256 844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24 --lineage "$RUN06/RUN_LINEAGE.jsonl" --epoch 40 --require-epochs 40 > "$L/sup.stdout" 2> "$L/sup.stderr"
RC=$?
date -u +%s.%N > "$L/t_exit_unix"
echo "$RC" > "$L/sup.rc"
echo "SUP_RC $RC"
nvidia-smi -i $GPU0 --query-gpu=timestamp,uuid,memory.used,utilization.gpu --format=csv > "$L/release_gpu.csv" 2>&1
nvidia-smi -i $GPU0 --query-compute-apps=pid,used_memory --format=csv > "$L/release_apps.csv" 2>&1
date -u +%s.%N > "$L/t_release_unix"
CMP=none
if [ -f "$OUT/SUMMARY_MIG.json" ]; then
  timeout -k 15s 900s env $E CUDA_VISIBLE_DEVICES= $PY -B "$B/compare_mig_r3.py" "$OUT" "$R/run_a1/formal/w/88e74499ad7fecb66bb18c84_formal_r0000.npz" d527b1aeb9a6d852e1fdb0e6d02b7ea2e9294e52302de6b4f3cb9e2e3e2a2e71 "$R/run_a1/certificate/w/88e74499ad7fecb66bb18c84_certificate_r0000.npz" 2459b29c9474be2671eb25bff1ad0eb33b4cfb1297d99b013bb1af2aacb0811b "$OUT/COMPARE.json" > "$L/compare.stdout" 2> "$L/compare.stderr"
  CMP=$?
fi
date -u +%s.%N > "$L/t_compare_end_unix"
echo "COMPARE_RC $CMP"
LEFT=$(tail -n +2 "$L/release_apps.csv" | tr -d '[:space:]')
if [ -z "$LEFT" ]; then REL=true; else REL=false; fi
echo '{"started": true, "sup_rc": '"$RC"', "compare_rc": "'"$CMP"'", "gpu0_released": '"$REL"'}' > "$L/CHAIN_DONE.json"
CHAIN
sha256sum "$L/chain.sh"
setsid nohup bash "$L/chain.sh" > "$L/chain.log" 2>&1 < /dev/null &
echo "CHAIN_PID $!"
sleep 30
cat "$L/chain.log"
cat "$L/sup.stdout" 2>/dev/null | cut -c1-600
tail -c 1500 "$L/sup.stderr" || true
echo LAUNCH_SCRIPT_DONE
