# CL286 stage B s10: preflight (nvidia-smi, df), remove own stage-A K test data on /mnt/evo (supplement 01 item 6),
# deploy code_b, GPU smoke on dev windows (R in memory, V write-compare-delete, positive N1 / N2 into DATA/smoke).
echo "=== nvidia-smi"; nvidia-smi
nvidia-smi --query-gpu=index,name,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
echo "=== df"; date -Iseconds; df -B1 /home /mnt/evo; df -h /home /mnt/evo; nproc; uptime; free -g | head -2
P=/home/thsxw/cl131; F7=$P/formal_s20261007; W=$P/cl286_noise_controls_execution; DD=$P/cl286_noise_controls_data
OLD=/mnt/evo/thsxw/cl286_noise_controls_execution
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $DD && { echo "STOP: $DD exists"; exit 3; }
test -e $W/code_b && { echo "STOP: code_b exists"; exit 3; }
test -e $W/stageB && { echo "STOP: stageB exists"; exit 3; }
FREE=$(df -B1 --output=avail /home | tail -1); test $FREE -ge 1000000000000 || { echo "STOP: /home free $FREE < 1 TB"; exit 3; }
echo "=== stage-A K test data before (own files)"; find $OLD -printf '%y %s %TY-%Tm-%TdT%TH:%TM %p\n' | sort -k4; du -sB1 $OLD
test "$(find $OLD -mindepth 1 -maxdepth 1 | sort | tr '
' ' ')" = "$OLD/k_dev $OLD/k_dev2 $OLD/k_test " || { echo "STOP: $OLD holds more than the K test dirs"; exit 3; }
test "$(find $OLD -type f ! -name HEADER.json ! -name INDEX.jsonl ! -name LEDGER.jsonl | wc -l)" = 0 || { echo "STOP: unexpected file kinds"; exit 3; }
find $OLD/k_dev $OLD/k_dev2 $OLD/k_test -depth -delete && rmdir $OLD
echo "=== after"; ls -la $OLD 2>&1; ls -la /mnt/evo/thsxw | grep -c cl286
mkdir -p $DD $W/code_b $W/stageB/gates $W/stageB/logs $W/stageB/runs $W/stageB/smoke
echo "__B64__" | base64 -d > $W/stageB/deploy_b1.tar
sha256sum $W/stageB/deploy_b1.tar
echo "$(sha256sum $W/stageB/deploy_b1.tar | cut -c1-64)" | grep -q '^__TARSHA__$' || { echo "STOP: tar SHA"; exit 4; }
tar xf $W/stageB/deploy_b1.tar -C $W/code_b && (cd $W/code_b && find . -type f | sort | xargs sha256sum)
# GPU choice: an idle card first, else the card with the most free memory if >= 8 GiB
GPU=$(nvidia-smi --query-gpu=index,memory.free,pci.bus_id --format=csv,noheader,nounits | while IFS=', ' read i fr bus; do
  n=$(nvidia-smi --query-compute-apps=gpu_bus_id --format=csv,noheader | grep -ci "${bus#00000000:}"); echo "$n $fr $i"; done | sort -k1,1n -k2,2nr | head -1)
echo "GPU candidates -> $GPU"
G=$(echo $GPU | awk '$1==0 {print $3; exit} $1>0 && $2>=8192 {print $3; exit}')
test -n "$G" || { echo "STOP: no card with >= 8 GiB free"; exit 5; }
echo "chosen GPU $G"
head -3 $W/dev/dev_windows.txt > $W/stageB/smoke/w3.txt
export CUDA_VISIBLE_DEVICES=$G CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH=$F7/code:$W/code_b OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
cd $W
S=$W/stageB/smoke
for c in "r --seed 20261006 --out $S/g --windows $W/dev/dev_windows.txt" \
         "v --seed 20261006 --out $S/g --vdata $DD/smoke/V --windows $S/w3.txt" \
         "pos --seed 20261006 --method N1 --a 0 --data $DD/smoke --out $S/runs --windows $S/w3.txt" \
         "pos --seed 20261006 --method N2 --a 0 --data $DD/smoke --out $S/runs --windows $S/w3.txt"; do
  echo "=== smoke: $c"; /usr/bin/time -v -o $S/time.tmp timeout 1500 nice -n 10 $PY -B code_b/cl286_gpu.py $c < /dev/null 2>&1 | tail -6; echo "rc=${PIPESTATUS[0]}"
  grep -E "Elapsed|Maximum resident" $S/time.tmp
done
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
for f in $S/g/GATE_R_20261006.json $S/g/GATE_V_20261006.json; do $PY -c "
import json,sys; d=json.load(open('$f')); print({k:d.get(k) for k in ('gate','passed','counts','max_abs_traj_xy_60f_m','max_abs_probs','max_abs_stored_xy30_m','top1_diff','row_traj_diff_hist','unequal_shards','files_left_in_w','gpu_mem','seconds','coverage_ok','fail_samples')}); print(d['env'])"; done
cat $S/g/V_20261006.jsonl | cut -c1-400
ls $S/runs; for f in $S/runs/*.json; do $PY -c "import json; d=json.load(open('$f')); print(d['method'], d['stats'], d['seconds'], d['gpu_mem'])"; done
du -sB1 $DD/smoke/*; find $DD/smoke -type f | wc -l; df -B1 /home | tail -1
date -Iseconds; echo === end
