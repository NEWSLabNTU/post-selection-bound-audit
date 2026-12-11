nvidia-smi
# CL308 resume 5, chain C: pin + pin check once (CPU), then two per-seed chains on two cards (RESUME5 item 3):
#   C06 = 10 positive partitions + seal + accept for 20261006 on GPU 1; C07 the same for 20261007 on GPU 0.
# Unchanged code (manifest_w1r4); each stage goes through stage.sh (admission per card, nice 19, sandbox).
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Ins
ps -o pid,args -u thsxw --no-headers | grep cl308 | grep -v grep && { echo "STOP: cl308 process running"; exit 3; }
ls "$S"/STOP* 2>/dev/null && { echo "STOP record present"; exit 3; }
[ -e "$S/YIELD" ] && { echo "YIELD present"; exit 3; }
( cd "$C" && sha256sum -c --quiet "$T/ctl/manifest_w1r4.sha256" && echo code_is_w1r4 ) || exit 3
for g in ROSTER P T U K PSEUDOTRUTH R_20261006 R_20261007 V_20261006 V_20261007; do
  $P -I -c "import json,sys;d=json.load(open('$W/gates/GATE_$g.json'));sys.exit(0 if d['passed'] else 1)" || { echo "STOP: $g not PASS"; exit 3; }
done
[ -f "$W/gates/GUARD_CHANGE_RECORD.json" ] || { echo "STOP: no GUARD_CHANGE_RECORD"; exit 3; }
sha256sum $W/gates/GATE_R_*.json $W/gates/GATE_V_*.json $W/gates/GUARD_CHANGE_RECORD.json
if grep -v -E '"h5_open_refused": 0, "h5py_file_calls": 0' "$S/H5GUARD.jsonl" | grep -q .; then echo "STOP: nonzero H5GUARD"; exit 3; fi
G6=GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581; G7=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
echo "pin cpu 0 -I -B $C/cl308_gpu.py pin" > "$T/ctl/plan_C0.txt"
echo "pincheck cpu 0 -I -B $C/cl308_gpu.py pincheck" >> "$T/ctl/plan_C0.txt"
for s in 20261006 20261007; do
  [ $s = 20261006 ] && G=$G6 || G=$G7
  {
  for p in N1:0 N1:1 N1:2 N1:3 N1b:0 N1b:1 N1b:2 N1b:3 N2:0 N2:1; do
    m=${p%:*}; i=${p#*:}
    echo "pos_${s}_${m}_${i} gpu:$G 6000000000 -I -B $C/cl308_gpu.py pos --seed $s --method $m --a $i"
  done
  echo "seal_$s cpu 0 -I -B $C/cl308_gpu.py seal --seed $s"
  echo "accept_$s cpu 0 -I -B $C/cl308_gpu.py accept --seed $s"
  } > "$T/ctl/plan_C_$s.txt"
done
sha256sum "$T/ctl/plan_C0.txt" "$T/ctl/plan_C_20261006.txt" "$T/ctl/plan_C_20261007.txt"
cat > "$T/ctl/run_C.sh" <<RUN
#!/bin/bash
# host-side orchestration only: pin once, then the two per-seed chains in parallel
bash $C/chain.sh $T/ctl/plan_C0.txt || exit \$?
bash $C/chain.sh $T/ctl/plan_C_20261006.txt > $S/chain_C_20261006.out 2>&1 &
sleep 30
bash $C/chain.sh $T/ctl/plan_C_20261007.txt > $S/chain_C_20261007.out 2>&1 &
wait
RUN
sha256sum "$T/ctl/run_C.sh"
python3 "$C/admission.py" entry precheck_C06 "gpu:$G6" 6000000000 | cut -c1-200; echo "rc $?"
python3 "$C/admission.py" entry precheck_C07 "gpu:$G7" 6000000000 | cut -c1-200; echo "rc $?"
nohup setsid bash "$T/ctl/run_C.sh" > "$S/chain_C0.out" 2>&1 < /dev/null &
echo "run_C pid $!"
sleep 90
tail -n 8 "$S/stages.log"; tail -n 3 "$W/logs/pin.log" "$W/logs/pincheck.log" 2>/dev/null | cut -c1-300
ls -la $W/gates/CODE_PIN.json 2>/dev/null && sha256sum $W/gates/CODE_PIN.json
ps -o pid,ni,stat,args -u thsxw --no-headers | grep -E "cl308_gpu" | grep -v -E "bwrap|grep" | cut -c1-150
date -Ins
echo === end
