nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
date -Iseconds
N=/home/thsxw/cl131/policy_pipeline_v1_0
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $N/runs/T8_planted_gpu1 && { echo "STOP: T8 output exists"; exit 3; }
G1=$(nvidia-smi --query-compute-apps=gpu_bus_id --format=csv,noheader | grep -ci "00000000:04:00.0")
echo "gpu1_compute_processes=$G1"
[ "$G1" = "0" ] || { echo "STOP: GPU1 has a compute process; use CPU instead"; exit 7; }
MPS=$(ps -eo comm | grep -c "cuda-mp[s]")
echo "mps_processes=$MPS"
[ "$MPS" = "0" ] || { echo "STOP: an MPS daemon is running; not connecting"; exit 8; }
echo "55c174272d7d961e5535a01f8c60e514557984cd8dcb3e3595b7d067cd745751  $N/code_s2/deploy_cl162_stage2.tar" | sha256sum -c - || { echo "STOP: code_s2 tar differs"; exit 4; }
cat > $N/t8.sh <<RUN
cd $N/code_s2
export CUDA_VISIBLE_DEVICES=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 TMPDIR=$N/tmp OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
/usr/bin/time -v -o $N/logs/T8.time nice -n 19 $PY -B -m cl162.run_pipeline --matched $N/code_s2/inputs/development_v2_matched_recordings.csv --stat-inference $N/code_s2/inputs/stat_inference.py --features $N/features --labels $N/labels/planted --threads 4 --device cuda --out $N/runs/T8_planted_gpu1 --timing $N/logs/T8.timing.json < /dev/null > $N/logs/T8.stdout 2> $N/logs/T8.stderr
echo "t8_rc=\$?" > $N/t8.rc
nice -n 19 $PY -B -m cl162.compare u $N/runs/T8_planted_gpu1 > $N/logs/cmp_T8.json 2>&1
du -sb $N/runs/T8_planted_gpu1 $N/runs/T8_planted_gpu1/* > $N/logs/T8.du 2>&1
RUN
sha256sum $N/t8.sh
nohup setsid sh $N/t8.sh < /dev/null > $N/logs/t8_wrapper.log 2>&1 &
echo $! > $N/t8.pid
sleep 60; nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader; tail -5 $N/logs/T8.stderr
echo === end
