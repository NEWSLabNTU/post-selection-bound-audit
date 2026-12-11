# CL286 stage B driver (detached): K rerun (CPU) -> R + V (GPU __GPU__, __J__ processes) -> 30 positive shares -> seal.
# Each phase must pass before the next one starts; any failure stops the driver and is written to stage.rc.
P=/home/thsxw/cl131; F7=$P/formal_s20261007; W=$P/cl286_noise_controls_execution; DD=$P/cl286_noise_controls_data
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
G=$W/stageB/gates; LG=$W/stageB/logs; RN=$W/stageB/runs; RC=$G/stage.rc
cd $W
export PYTHONPATH=$F7/code:$W/code_b CUBLAS_WORKSPACE_CONFIG=:4096:8 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
echo "start=$(date -Iseconds) driver_pid=$$" > $RC
stop() { echo "stopped=$1 $(date -Iseconds)" >> $RC; exit 1; }
# ---- phase 1: gate K rerun (CPU only)
( export CUDA_VISIBLE_DEVICES= TMPDIR=$W/tmp CL286_TMP=$W/tmp
  /usr/bin/time -v -o $LG/k.time nice -n 19 $PY -B code_b/cl286_gates.py k --out $G --kdata $DD/k_test --workers __KW__ < /dev/null > $LG/k.log 2>&1 )
r=$?; echo "k_rc=$r $(date -Iseconds)" >> $RC; test $r -eq 0 || stop K
# ---- phase 2: gates R and V, three seeds each, on GPU __GPU__
export CUDA_VISIBLE_DEVICES=__GPU__
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader > $LG/gpu_before_rv.txt
for s in 20261006 20261007 20261008; do echo "r --seed $s --out $G"; echo "v --seed $s --out $G --vdata $DD/V"; done > $RN/rv_jobs.txt
cat $RN/rv_jobs.txt | xargs -P __J__ -I{} sh -c 'n=$(echo "{}" | awk "{print \$1\"_\"\$3}"); /usr/bin/time -v -o '$LG'/$n.time nice -n 10 '$PY' -B code_b/cl286_gpu.py {} < /dev/null > '$LG'/$n.log 2>&1; echo "$n rc=$?" >> '$RC
$PY -B code_b/cl286_gpu.py rv --out $G < /dev/null > $LG/rv.log 2>&1
r=$?; echo "rv_rc=$r $(date -Iseconds)" >> $RC; test $r -eq 0 || stop RV
# ---- phase 3: positive forwards, 24 N1/N1b shares + 6 N2 shares
for s in 20261006 20261007 20261008; do
  for m in N2 N1 N1b; do n=4; test $m = N2 && n=2; i=0; while [ $i -lt $n ]; do echo "$s $m $i"; i=$((i+1)); done; done
done > $RN/pos_jobs.txt
cat $RN/pos_jobs.txt | xargs -P __J__ -L 1 sh -c '/usr/bin/time -v -o '$LG'/pos_$0_$1_$2.time nice -n 10 '$PY' -B code_b/cl286_gpu.py pos --seed $0 --method $1 --a $2 --data '$DD' --out '$RN' < /dev/null > '$LG'/pos_$0_$1_$2.log 2>&1; echo "pos_$0_$1_$2 rc=$?" >> '$RC
test $(ls $RN/POS_*.json 2>/dev/null | wc -l) -eq 30 || stop POS
echo "pos_done $(date -Iseconds) home_free=$(df -B1 --output=avail /home | tail -1)" >> $RC
# ---- phase 4: gate 8, per-file seal (CPU only)
( export CUDA_VISIBLE_DEVICES=
  /usr/bin/time -v -o $LG/seal.time nice -n 19 $PY -B code_b/cl286_gpu.py seal --data $DD --out $G --workers 6 < /dev/null > $LG/seal.log 2>&1 )
r=$?; echo "seal_rc=$r $(date -Iseconds)" >> $RC; test $r -eq 0 || stop SEAL
echo "end=$(date -Iseconds) home_free=$(df -B1 --output=avail /home | tail -1)" >> $RC
