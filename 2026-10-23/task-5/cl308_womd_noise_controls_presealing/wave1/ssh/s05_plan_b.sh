nvidia-smi
# CL308 s05: after chain A passed, start chain B: stub rehearsal of the model-stage code on a window subset (CPU, traced),
# then gate R and gate V for both seeds on the chosen card.  The code pin is NOT in this chain (R is reviewed first).
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status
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
GPU=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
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
