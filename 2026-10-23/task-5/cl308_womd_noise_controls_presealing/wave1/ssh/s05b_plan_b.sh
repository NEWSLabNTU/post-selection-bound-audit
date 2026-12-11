nvidia-smi
# CL308 s05: after chain A passed, start chain B: stub rehearsal of the model-stage code on a window subset (CPU, traced),
# then gate R and gate V for both seeds on the chosen card.  The code pin is NOT in this chain (R is reviewed first).
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status
python3 -c "import json;d=json.load(open('$W/gates/GATE_PSEUDOTRUTH.json'));print({k:d.get(k) for k in ('passed','seconds','failures','fixtures_passed','real_passed')})"
sha256sum $W/gates/GATE_K.json $W/gates/GATE_PSEUDOTRUTH.json
for g in ROSTER P T U K PSEUDOTRUTH; do
  python3 -c "import json,sys;d=json.load(open('$W/gates/GATE_$g.json'));sys.exit(0 if d['passed'] else 1)" || { echo "STOP: $g not PASS"; exit 3; }
done
ls "$S"/STOP* 2>/dev/null && { echo "STOP record present"; exit 3; }
( cd "$C" && sha256sum -c --quiet "$T/ctl/manifest_s03.sha256" && echo code_unchanged )
python3 - <<'PY'
import json
rows = [json.loads(l) for l in open('/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/IDENTITY_MAP.jsonl')]
pick = []
pick += [r for r in rows if r['L'] == 0 and r['k'] < 14][:2]
pick += [r for r in rows if r['L'] == 0 and r['k'] == 14][:1]
pick += [r for r in rows if r['L'] > 32 and (r['k'] * r['L']) % 128 not in (0,)][:3]
pick += [r for r in rows if r['L'] == 32][:1]
pick += [r for r in rows if 0 < r['L'] < 4][:2]
ids = sorted({r['scenario_id'] for r in pick}, key=lambda s: s.encode())
open('/home/thsxw/cl131/cl308_womd_noise_w1/work/rehearsal_windows.txt', 'w').write('\n'.join(ids) + '\n')
print('rehearsal windows', len(ids), [(r['k'], r['L']) for r in pick])
PY
mkdir -p "$W/rehearsal"
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
# card choice (dispatch ruling 2): an idle card (no compute apps) first, else the card with the most free memory >= 8192 MiB
GPU=$(python3 - <<'PY'
import subprocess
q = subprocess.check_output(['nvidia-smi', '--query-gpu=uuid,memory.free', '--format=csv,noheader,nounits'], text=True)
apps = subprocess.check_output(['nvidia-smi', '--query-compute-apps=gpu_uuid', '--format=csv,noheader'], text=True)
busy = {l.strip() for l in apps.splitlines() if l.strip()}
cards = [(u.strip(), int(f)) for u, f in (l.split(',') for l in q.splitlines())]
idle = [c for c in cards if c[0] not in busy and c[1] >= 8192]
pick = max(idle or [c for c in cards if c[1] >= 8192] or [('NONE', 0)], key=lambda c: c[1])
print(pick[0])
PY
)
echo "chosen card $GPU"
[ "$GPU" = NONE ] && { echo "no card with >= 8192 MiB free"; exit 3; }
cat > "$T/ctl/plan_B.txt" <<PLAN
reh_r cpu 0 -I -B $C/cl308_gpu.py r --seed 20261006 --stub --windows $W/rehearsal_windows.txt --trace $W/rehearsal/trace_r.json
reh_v cpu 100000000 -I -B $C/cl308_gpu.py v --seed 20261006 --stub --windows $W/rehearsal_windows.txt --trace $W/rehearsal/trace_v.json
reh_pos_N1_0 cpu 100000000 -I -B $C/cl308_gpu.py pos --seed 20261006 --method N1 --a 0 --stub --windows $W/rehearsal_windows.txt --trace $W/rehearsal/trace_pos_N1_0.json
reh_pos_N1b_3 cpu 100000000 -I -B $C/cl308_gpu.py pos --seed 20261006 --method N1b --a 3 --stub --windows $W/rehearsal_windows.txt --trace $W/rehearsal/trace_pos_N1b_3.json
reh_pos_N2_1 cpu 100000000 -I -B $C/cl308_gpu.py pos --seed 20261006 --method N2 --a 1 --stub --windows $W/rehearsal_windows.txt --trace $W/rehearsal/trace_pos_N2_1.json
r_20261006 gpu:$GPU 0 -I -B $C/cl308_gpu.py r --seed 20261006
v_20261006 gpu:$GPU 100000000 -I -B $C/cl308_gpu.py v --seed 20261006
r_20261007 gpu:$GPU 0 -I -B $C/cl308_gpu.py r --seed 20261007
v_20261007 gpu:$GPU 100000000 -I -B $C/cl308_gpu.py v --seed 20261007
PLAN
sha256sum "$T/ctl/plan_B.txt"
python3 "$C/admission.py" entry precheck_B "gpu:$GPU" 0
nohup setsid bash "$C/chain.sh" "$T/ctl/plan_B.txt" > "$S/chain_B.out" 2>&1 < /dev/null &
echo "chain B pid $!"
sleep 30
tail -n 4 "$S/stages.log"; tail -n 3 "$W/logs/reh_r.log" 2>/dev/null
echo === end
