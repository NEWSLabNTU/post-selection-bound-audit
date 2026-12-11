nvidia-smi
# CL308 w1r4 chain C (after R review): pin, pin check, ten positive partitions per seed on the chosen card, seal and
# section-6 acceptance per seed.  Unchanged code; one worker at a time via chain.sh / stage.sh.
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status
for g in ROSTER P T U K PSEUDOTRUTH R_20261006 R_20261007 V_20261006 V_20261007; do
  python3 -c "import json,sys;d=json.load(open('$W/gates/GATE_$g.json'));sys.exit(0 if d['passed'] else 1)" || { echo "STOP: $g not PASS"; exit 3; }
done
ls "$S"/STOP* 2>/dev/null && { echo "STOP record present"; exit 3; }
[ -e "$S/YIELD" ] && { echo "YIELD present"; exit 3; }
( cd "$C" && sha256sum -c --quiet "$T/ctl/manifest_w1r4.sha256" && echo code_is_w1r4 ) || exit 3
[ -f "$W/gates/GUARD_CHANGE_RECORD.json" ] || { echo "STOP: no GUARD_CHANGE_RECORD"; exit 3; }
sha256sum $W/gates/GATE_R_*.json $W/gates/GATE_V_*.json $W/gates/GUARD_CHANGE_RECORD.json
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
GPU=$($P -I -B "$T/ctl/w1r3_notes/choose_card.py"); echo "chosen card $GPU"; [ "$GPU" = NONE ] && { echo "STOP: no card"; exit 3; }
{
echo "pin cpu 0 -I -B $C/cl308_gpu.py pin"
echo "pincheck cpu 0 -I -B $C/cl308_gpu.py pincheck"
for s in 20261006 20261007; do
  for p in N1:0 N1:1 N1:2 N1:3 N1b:0 N1b:1 N1b:2 N1b:3 N2:0 N2:1; do
    m=${p%:*}; i=${p#*:}
    echo "pos_${s}_${m}_${i} gpu:$GPU 6000000000 -I -B $C/cl308_gpu.py pos --seed $s --method $m --a $i"
  done
  echo "seal_$s cpu 0 -I -B $C/cl308_gpu.py seal --seed $s"
  echo "accept_$s cpu 0 -I -B $C/cl308_gpu.py accept --seed $s"
done
} > "$T/ctl/plan_C.txt"
cat "$T/ctl/plan_C.txt" | cut -c1-120; sha256sum "$T/ctl/plan_C.txt"
python3 "$C/admission.py" entry precheck_C "gpu:$GPU" 0; echo "admission rc $?"
nohup setsid bash "$C/chain.sh" "$T/ctl/plan_C.txt" > "$S/chain_C.out" 2>&1 < /dev/null &
echo "chain C pid $!"
sleep 30
tail -n 4 "$S/stages.log"; tail -n 3 "$W/logs/pin.log" 2>/dev/null
echo === end
