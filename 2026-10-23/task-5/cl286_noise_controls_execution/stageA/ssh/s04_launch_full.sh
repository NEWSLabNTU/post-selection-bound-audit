nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds; uptime; free -g | head -2; df -B1 /mnt/evo/thsxw | tail -1
# CL286 stage A s04: full label-free gates P/T/U, K, pseudo-truth with code v2 (CPU only, nice 19, detached, no truth).
P=/home/thsxw/cl131; F7=$P/formal_s20261007; W=$P/cl286_noise_controls_execution; D=/mnt/evo/thsxw/cl286_noise_controls_execution
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd $W || exit 3
test -e gates && { echo "STOP: gates exists"; exit 3; }
test -e $D/k_test && { echo "STOP: k_test exists"; exit 3; }
(cd code && sha256sum cl286_analysis.py cl286_constructed.py cl286_forward.py cl286_gates.py tests/__init__.py tests/cl286_reference.py) > gates_code.sha256
cat gates_code.sha256
grep -q '^8c8892bdd0a1dea06bff8d487fb1783376f41fcc552763f14abeccbd77bcd535  cl286_gates.py$' gates_code.sha256 || { echo "STOP: code"; exit 4; }
mkdir -p gates
cat > run_gates.sh <<RUN
cd $W
export CUDA_VISIBLE_DEVICES= PYTHONPATH=$F7/code:$W/code CL286_TMP=$W/tmp TMPDIR=$W/tmp OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
COM="--cl152 $P/formal_s20261006/cl182/cl152_desc.py --stat-inference $P/cl152_desc/stat_inference.py --city-csv $P/cl152_desc/inputs/development_v2_full_recordings.csv --cl168 $P/cl168_cross_seed/cl168_cross.py"
echo "start=\$(date -Iseconds)" > gates/stage.rc
( /usr/bin/time -v -o logs/pseudo.time nice -n 19 $PY -B code/cl286_gates.py pseudo --out gates --workers 4 \$COM < /dev/null > logs/pseudo.log 2>&1; echo "pseudo_rc=\$?" >> gates/stage.rc ) &
( /usr/bin/time -v -o logs/k.time nice -n 19 $PY -B code/cl286_gates.py k --out gates --kdata $D/k_test --workers 8 < /dev/null > logs/k.log 2>&1; echo "k_rc=\$?" >> gates/stage.rc ) &
( /usr/bin/time -v -o logs/ptu.time nice -n 19 $PY -B code/cl286_gates.py ptu --out gates --workers 10 < /dev/null > logs/ptu.log 2>&1; echo "ptu_rc=\$?" >> gates/stage.rc ) &
wait
echo "end=\$(date -Iseconds)" >> gates/stage.rc
RUN
sha256sum run_gates.sh; cat run_gates.sh | head -12
nohup setsid sh run_gates.sh < /dev/null > logs/run_gates_wrapper.log 2>&1 &
echo $! > gates/run.pid
sleep 15; ps -o pid,lstart,stat,args --ppid $(cat gates/run.pid) | cut -c1-160; ps -eo pid,ni,args | grep cl286_gates | grep -v grep | wc -l
date -Iseconds
echo === end
