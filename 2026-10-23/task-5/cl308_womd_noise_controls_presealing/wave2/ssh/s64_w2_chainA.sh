nvidia-smi
# CL477 step 4: chain W2A = roster_w2 -> k_w2 -> pseudo_w2 -> r_20261008 -> v_20261008 -> pin_w2 -> pincheck_w2.
# The positives are NOT in this chain (step 5: hold until PUSH58_DONE.md).  GPU stages on GPU 0 (wave-1 card rule).
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status
date -Ins
ps -o pid,args -u thsxw --no-headers | grep -E "cl308_(cpu|gpu)|chain.sh" | grep -v grep && { echo "STOP: a cl308 process is running"; exit 3; }
ls $S | grep -qE "^STOP|^YIELD" && { echo "STOP: STOP / YIELD present"; exit 3; }
( cd "$C" && sha256sum -c --quiet "$T/ctl/manifest_w2.sha256" && echo code_is_w2 ) || exit 3
[ -e "$W/ktest" ] && { echo "STOP: work/ktest exists"; exit 3; }
for f in GATE_ROSTER.json IDENTITY_MAP.jsonl GATE_K.json GATE_PSEUDOTRUTH.json CODE_PIN.json; do [ -e "$W/gates/$f" ] && { echo "STOP: $f still in gates"; exit 3; }; done
G0=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
cat > "$T/ctl/plan_W2A.txt" <<PLAN
roster_w2 cpu 1000000000 -I -B $C/cl308_cpu.py roster
k_w2 cpu 30000000000 -I -B $C/cl308_cpu.py k
pseudo_w2 cpu 1000000000 -I -B $C/cl308_cpu.py pseudo
r_20261008 gpu:$G0 0 -I -B $C/cl308_gpu.py r --seed 20261008
v_20261008 gpu:$G0 100000000 -I -B $C/cl308_gpu.py v --seed 20261008
pin_w2 cpu 0 -I -B $C/cl308_gpu.py pin
pincheck_w2 cpu 0 -I -B $C/cl308_gpu.py pincheck
PLAN
sha256sum "$T/ctl/plan_W2A.txt"; cut -c1-100 "$T/ctl/plan_W2A.txt"
python3 "$C/admission.py" entry precheck_W2A cpu 30000000000 | cut -c1-300; echo "admission rc $?"
nohup setsid bash "$C/chain.sh" "$T/ctl/plan_W2A.txt" > "$S/chain_W2A.out" 2>&1 < /dev/null &
echo "chain W2A pid $!"
sleep 90
tail -n 4 $S/stages.log; tail -n 5 $W/logs/roster_w2.log | cut -c1-300
ps -o pid,ni,stat,args -u thsxw --no-headers | grep -E "cl308_cpu" | grep -v -E "bwrap|grep" | cut -c1-140
date -Ins
echo === end
