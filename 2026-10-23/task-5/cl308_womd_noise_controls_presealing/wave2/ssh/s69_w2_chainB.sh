nvidia-smi
# CL477 steps 5-6: chain W2B = ten positive partitions of 20261008, seal, section-6 acceptance, all on GPU 0.
# Step-5 condition: PUSH58_DONE.md 5154bf07f40cc6a9d6fd022af1a8b007894148107b3cd3a6a3ea003f69ac2052 (checked locally).
# Refuses unless pincheck_w2 ended rc 0, chain W2A has exited, the wave-2 gates pass and no STOP / YIELD exists.
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
G0=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
date -Ins
[ -f "$S/pincheck_w2.rc" ] && [ "$(cat "$S/pincheck_w2.rc")" = 0 ] || { echo "NOT STARTED: pincheck_w2 has not passed"; exit 3; }
ps -o pid,args -u thsxw --no-headers | grep -E "cl308_(cpu|gpu)|chain.sh" | grep -v grep && { echo "NOT STARTED: a cl308 process is running"; exit 3; }
ls "$S" | grep -qE "^STOP|^YIELD" && { echo "NOT STARTED: STOP / YIELD present"; exit 3; }
[ -e "$T/ctl/plan_W2B.txt" ] && { echo "NOT STARTED: plan_W2B exists already"; exit 3; }
( cd "$C" && sha256sum -c --quiet "$T/ctl/manifest_w2.sha256" && echo code_is_w2 ) || { echo "NOT STARTED: code differs from manifest_w2"; exit 3; }
$P -I -B - <<'PY' || exit 3
import hashlib, json, sys
G = '/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/'
load = lambda n: json.load(open(G + n))
sha = lambda n: hashlib.sha256(open(G + n, 'rb').read()).hexdigest()
names = ('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH', 'R_20261008', 'V_20261008')
bad = [n for n in names if load('GATE_%s.json' % n).get('passed') is not True]
r = load('GATE_R_20261008.json')
if r['t1d_stop'] or r['top1_diff'] or (r['needs_investigation_gt_1e-4_m'] and not r['investigation']['explained']):
    bad.append('R_20261008 reading')
pin = load('CODE_PIN.json')
for n in ('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH'):
    if pin['gate_receipts'][n] != sha('GATE_%s.json' % n):
        bad.append('pin does not bind %s' % n)
if '20261008' not in pin['config']['binds']:
    bad.append('pin is not the wave-2 pin')
for n in names:
    print(n, sha('GATE_%s.json' % n))
print('CODE_PIN', sha('CODE_PIN.json'))
print('NOT STARTED: %s' % bad if bad else 'gates ok')
sys.exit(1 if bad else 0)
PY
if grep -v -E '"h5_open_refused": 0, "h5py_file_calls": 0' "$S/H5GUARD.jsonl" | grep -q .; then echo "NOT STARTED: nonzero h5py count"; exit 3; fi
# admission does not recognise CL417 training, so look at GPU 0 directly
for p in $(nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader | grep "$G0" | cut -d, -f2); do
  if tr '\0' ' ' < "/proc/$p/cmdline" 2>/dev/null | grep -q "cl417.*train_entry"; then echo "NOT STARTED: CL417 training $p on GPU 0"; exit 3; fi
done
python3 "$C/admission.py" entry precheck_W2B "gpu:$G0" 6000000000 > "$T/ctl/admission_W2B.json" || { echo "NOT STARTED: admission"; cut -c1-400 "$T/ctl/admission_W2B.json"; exit 3; }
{
for p in N1:0 N1:1 N1:2 N1:3 N1b:0 N1b:1 N1b:2 N1b:3 N2:0 N2:1; do
  echo "pos_20261008_${p%:*}_${p#*:} gpu:$G0 6000000000 -I -B $C/cl308_gpu.py pos --seed 20261008 --method ${p%:*} --a ${p#*:}"
done
echo "seal_20261008 cpu 0 -I -B $C/cl308_gpu.py seal --seed 20261008"
echo "accept_20261008 cpu 0 -I -B $C/cl308_gpu.py accept --seed 20261008"
} > "$T/ctl/plan_W2B.txt"
sha256sum "$T/ctl/plan_W2B.txt"
echo "$(date -Ins) CL477 step 5 condition met (PUSH58_DONE 5154bf07..., pincheck_w2 rc 0); chain W2B starts" >> "$S/stages.log"
nohup setsid bash "$C/chain.sh" "$T/ctl/plan_W2B.txt" > "$S/chain_W2B.out" 2>&1 < /dev/null &
echo "chain W2B pid $!"
sleep 60
tail -n 4 "$S/stages.log"
date -Ins
echo === end
