nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
# CL308 w1r5: CL417 retraining occupies GPU 1 (RESUME5 item 3: do not take its card).  After run_C's two per-seed chains
# were blocked by STOP_cl417card, run all positives on GPU 0 in one chain (one CL308 worker per card, unchanged code).
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status; N=$T/ctl/w1r5_notes
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
G7=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
date -Ins
for i in $(seq 1 12); do pgrep -u thsxw -f "$T/ctl/run_C.sh" >/dev/null || break; echo "hb $(date +%T) run_C still running"; sleep 10; done
pgrep -u thsxw -f "$T/ctl/run_C.sh" && { echo "STOP: run_C still running"; exit 3; }
ps -o pid,args -u thsxw --no-headers | grep cl308 | grep -v grep && { echo "STOP: cl308 process running"; exit 3; }
tail -n 8 $S/stages.log
cat $S/chain_C0.out $S/chain_C_20261006.out $S/chain_C_20261007.out 2>/dev/null | tail -n 6
ls $W/data 2>/dev/null | head; [ "$(ls "$S"/STOP* 2>/dev/null)" = "$S/STOP_cl417card" ] || { echo "STOP: unexpected STOP set"; ls $S | grep STOP; exit 3; }
mv "$S/STOP_cl417card" "$N/STOP_cl417card"
for f in chain_C_20261006.out chain_C_20261007.out; do [ -e "$S/$f" ] && mv "$S/$f" "$N/$f.blocked"; done
echo "$(date -Ins) CL417 retraining (train_entry.py, cl417-mx-s20261007-v1, pid 1118473) on GPU 1; per-seed chains were blocked before any positive stage started; all positives now run on GPU 0 in one chain (RESUME5 item 3)" > "$N/NOTE_cl417card.txt"
echo "$(date -Ins) STOP_cl417card archived; chain C_gpu0 (positives, seal, accept for both seeds on GPU 0) starts" >> "$S/stages.log"
{
for s in 20261006 20261007; do
  for p in N1:0 N1:1 N1:2 N1:3 N1b:0 N1b:1 N1b:2 N1b:3 N2:0 N2:1; do
    m=${p%:*}; i=${p#*:}
    echo "pos_${s}_${m}_${i} gpu:$G7 6000000000 -I -B $C/cl308_gpu.py pos --seed $s --method $m --a $i"
  done
  echo "seal_$s cpu 0 -I -B $C/cl308_gpu.py seal --seed $s"
  echo "accept_$s cpu 0 -I -B $C/cl308_gpu.py accept --seed $s"
done
} > "$T/ctl/plan_C_gpu0.txt"
sha256sum "$T/ctl/plan_C_gpu0.txt"; grep -c "" "$T/ctl/plan_C_gpu0.txt"
python3 "$C/admission.py" entry precheck_C_gpu0 "gpu:$G7" 6000000000 | cut -c1-200; echo "rc $?"
nohup setsid bash "$C/chain.sh" "$T/ctl/plan_C_gpu0.txt" > "$S/chain_C_gpu0.out" 2>&1 < /dev/null &
echo "chain C_gpu0 pid $!"
sleep 75
tail -n 4 $S/stages.log; tail -n 3 $W/logs/pos_20261006_N1_0.log | cut -c1-300
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
date -Ins
echo === end
