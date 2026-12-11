date -Iseconds
nvidia-smi
nvidia-smi --query-gpu=index,pci.bus_id,memory.total,memory.used,memory.free --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
ps -o pid,user,etime,args -p 1086229 | cut -c1-300
N=/home/thsxw/cl131/policy_pipeline_v1_0
B=$N/cl162b
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $B/run.sh && { echo "STOP: run.sh exists"; exit 3; }
echo "55c174272d7d961e5535a01f8c60e514557984cd8dcb3e3595b7d067cd745751  $N/code_s2/deploy_cl162_stage2.tar" | sha256sum -c - || { echo "STOP: code_s2 tar differs"; exit 4; }
echo "77177fb9dafc99e5eb47a4d3edb97470c071bc84edbd11070d57bd6f8ac6eab8  $B/code/deploy_cl162b.tar" | sha256sum -c - || { echo "STOP: cl162b tar differs"; exit 4; }
echo "feade7c6dc588383861e29575e1da1518fb841a88184c26a2e93258d97ac564d  $B/code/cl162b_fit.py" | sha256sum -c - || { echo "STOP: driver differs"; exit 4; }
F0=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0)
F1=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 1)
P0=$(nvidia-smi --query-compute-apps=gpu_bus_id --format=csv,noheader | grep -ci "00000000:02:00.0")
P1=$(nvidia-smi --query-compute-apps=gpu_bus_id --format=csv,noheader | grep -ci "00000000:04:00.0")
echo "gpu0_free_MiB=$F0 gpu0_compute_procs=$P0 gpu1_free_MiB=$F1 gpu1_compute_procs=$P1"
[ "$P0" -gt 0 ] || { echo "STOP: GPU0 has no compute process now; card rule must be re-decided"; exit 7; }
[ "$F1" -ge 4096 ] || { echo "STOP: GPU1 free < 4 GB"; exit 7; }
[ "$F1" -ge "$F0" ] || { echo "STOP: GPU1 no longer has the larger free memory; re-decide"; exit 7; }
MPS=$(ps -eo comm | grep -c "cuda-mp[s]")
echo "mps_processes=$MPS"
[ "$MPS" = "0" ] || { echo "STOP: an MPS daemon is running; not connecting"; exit 8; }
cat > $B/run.sh <<RUN
cd $N/code_s2
export CUDA_VISIBLE_DEVICES=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 TMPDIR=$N/tmp OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
fit() { name=\$1; clip=\$2; date -Iseconds > $B/logs/\$name.start; nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader > $B/logs/\$name.gpu_at_start; /usr/bin/time -v -o $B/logs/\$name.time nice -n 19 $PY -B $B/code/cl162b_fit.py $N/code_s2 $N/features $N/labels/heavy $B/runs/\$name \$clip cuda 4 < /dev/null > $B/logs/\$name.stdout 2> $B/logs/\$name.stderr; rc=\$?; echo "\${name}_rc=\$rc" >> $B/run.rc; date -Iseconds > $B/logs/\$name.end; return \$rc; }
fit run1_noclip none && fit run2_noclip none && fit run3_clip5 5.0
nice -n 19 $PY -B $B/code/cl162b_compare.py $B/runs/run1_noclip $B/runs/run2_noclip $B/runs/run3_clip5 > $B/logs/cmp.json 2> $B/logs/cmp.stderr
echo "compare_rc=\$?" >> $B/run.rc
RUN
sha256sum $B/run.sh
nohup setsid sh $B/run.sh < /dev/null > $B/logs/run_wrapper.log 2>&1 &
echo $! > $B/run.pid
sleep 45; nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader; tail -3 $B/logs/run1_noclip.stderr
echo === end
