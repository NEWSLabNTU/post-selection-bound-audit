nvidia-smi
# CL308 resume 5 (dispatch PROMPT_CL308_WAVE1_RESUME5 0c03b910...): R 20261006 passed (explained investigation, T1D
# 0.0007 mm); archive STOP_forecast; two chains on two cards: seed 20261006 V on its card, seed 20261007 R+V on the
# other card if admissible (>= 8192 MiB, no training, no CL308 there), else queued after seed 20261006 on the same card.
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status; N=$T/ctl/w1r5_notes
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Ins
ps -o pid,args -u thsxw --no-headers | grep cl308 | grep -v grep && { echo "STOP: cl308 process running"; exit 3; }
( cd "$C" && sha256sum -c --quiet "$T/ctl/manifest_w1r4.sha256" && echo code_is_w1r4 ) || exit 3
$P -I -c "import json,sys;d=json.load(open('$W/gates/GATE_R_20261006.json'));sys.exit(0 if d['passed'] and not d['t1d_stop'] and (not d['needs_investigation_gt_1e-4_m'] or d['investigation']['explained']) else 1)" || { echo "STOP: R 20261006 not acceptable"; exit 3; }
[ "$(ls "$S"/STOP* 2>/dev/null)" = "$S/STOP_forecast" ] || { echo "STOP: unexpected STOP set"; exit 3; }
mkdir "$N" || exit 3
mv "$S/STOP_forecast" "$N/STOP_forecast"
for f in v_20261006.rc chain_B4.out; do [ -e "$S/$f" ] && mv "$S/$f" "$N/$f.w1r4"; done
echo "$(date -Ins) STOP_forecast archived: dispatch PROMPT_CL308_WAVE1_RESUME5 (0c03b91026a36ec2ab11ad71a80393424f3d9c4227dd121e85b63df355b43e92) raises the lines to 40 h per seed / 80 h pair; R 20261006 passed (max 2.94e-4 m explained by batch shape; top1_diff 0; T1D mean 0.0007 mm); forecast v5 median 24.7 h per seed" > "$N/NOTE_STOP_forecast.txt"
echo "$(date -Ins) RESUME5: STOP_forecast archived to ctl/w1r5_notes (dispatch 0c03b910...); chains B5_06 / B5_07 start" >> "$S/stages.log"
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
G6=GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581; G7=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
python3 "$C/admission.py" entry probe_card_06 "gpu:$G6" 0 > "$N/admission_G6.json"; A6=$?
python3 "$C/admission.py" entry probe_card_07 "gpu:$G7" 0 > "$N/admission_G7.json"; A7=$?
echo "admission G6 rc $A6, G7 rc $A7"; cut -c1-400 "$N/admission_G7.json"
if [ "$A6" = 0 ] && [ "$A7" = 0 ]; then
  printf 'v_20261006 gpu:%s 100000000 -I -B %s/cl308_gpu.py v --seed 20261006\n' "$G6" "$C" > "$T/ctl/plan_B5_06.txt"
  printf 'r_20261007 gpu:%s 0 -I -B %s/cl308_gpu.py r --seed 20261007\nv_20261007 gpu:%s 100000000 -I -B %s/cl308_gpu.py v --seed 20261007\n' "$G7" "$C" "$G7" "$C" > "$T/ctl/plan_B5_07.txt"
  sha256sum "$T/ctl/plan_B5_06.txt" "$T/ctl/plan_B5_07.txt"
  nohup setsid bash "$C/chain.sh" "$T/ctl/plan_B5_06.txt" > "$S/chain_B5_06.out" 2>&1 < /dev/null &
  echo "chain B5_06 pid $!"
  sleep 20
  nohup setsid bash "$C/chain.sh" "$T/ctl/plan_B5_07.txt" > "$S/chain_B5_07.out" 2>&1 < /dev/null &
  echo "chain B5_07 pid $!"
elif [ "$A6" = 0 ]; then
  printf 'v_20261006 gpu:%s 100000000 -I -B %s/cl308_gpu.py v --seed 20261006\nr_20261007 gpu:%s 0 -I -B %s/cl308_gpu.py r --seed 20261007\nv_20261007 gpu:%s 100000000 -I -B %s/cl308_gpu.py v --seed 20261007\n' "$G6" "$C" "$G6" "$C" "$G6" "$C" > "$T/ctl/plan_B5_06.txt"
  sha256sum "$T/ctl/plan_B5_06.txt"
  nohup setsid bash "$C/chain.sh" "$T/ctl/plan_B5_06.txt" > "$S/chain_B5_06.out" 2>&1 < /dev/null &
  echo "single chain B5_06 pid $!"
else
  echo "STOP: card for seed 20261006 not admissible now (rc $A6)"; exit 3
fi
sleep 75
tail -n 6 "$S/stages.log"
ps -o pid,ni,stat,args -u thsxw --no-headers | grep -E "cl308_gpu" | grep -v -E "bwrap|grep" | cut -c1-150
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
date -Ins
echo === end
