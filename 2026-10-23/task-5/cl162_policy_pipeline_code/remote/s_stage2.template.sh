nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
date -Iseconds
uptime
N=/home/thsxw/cl131/policy_pipeline_v1_0
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $N/stage2.sh && { echo "STOP: stage2 exists"; exit 3; }
test -e $N/code_s2 && { echo "STOP: code_s2 exists"; exit 3; }
mkdir -p $N/code_s2 && cd $N/code_s2 && echo '__B64__' | base64 -d > deploy_cl162_stage2.tar && sha256sum deploy_cl162_stage2.tar && tar -xf deploy_cl162_stage2.tar < /dev/null && sha256sum cl162/*.py tests/*.py inputs/*.py inputs/*.csv
cat > $N/stage2.sh <<RUN
cd $N/code_s2
export CUDA_VISIBLE_DEVICES= TMPDIR=$N/tmp OMP_NUM_THREADS=__T__ MKL_NUM_THREADS=__T__ OPENBLAS_NUM_THREADS=__T__
COMMON="--matched $N/code_s2/inputs/development_v2_matched_recordings.csv --stat-inference $N/code_s2/inputs/stat_inference.py --features $N/features --budgets __B__ --threads __T__ --device cpu"
run() { name=\$1; shift; /usr/bin/time -v -o $N/logs/\$name.time nice -n 19 $PY -B -m cl162.run_pipeline \$COMMON --out $N/runs/\$name --timing $N/logs/\$name.timing.json "\$@" < /dev/null > $N/logs/\$name.stdout 2> $N/logs/\$name.stderr; echo "\${name}_rc=\$?" >> $N/stage2.rc; }
run planted_r --labels $N/labels/planted &
run noise_r --labels $N/labels/noise &
run planted_r_shuf2 --labels $N/labels/planted --test-shuffle-fold 2 &
wait
run noise_r_repeat --labels $N/labels/noise &
run planted_r_clip5 --labels $N/labels/planted --clip 5.0 &
run heavy_r --labels $N/labels/heavy &
wait
nice -n 19 $PY -B -m cl162.compare t6 $N/runs/noise_r $N/runs/noise_r_repeat > $N/logs/cmp_T6.json 2>&1
nice -n 19 $PY -B -m cl162.compare t4 $N/runs/planted_r $N/runs/planted_r_shuf2 2 > $N/logs/cmp_T4.json 2>&1
nice -n 19 $PY -B -m cl162.compare u $N/runs/noise_r > $N/logs/cmp_T5_noise.json 2>&1
nice -n 19 $PY -B -m cl162.compare u $N/runs/planted_r > $N/logs/cmp_T5_planted.json 2>&1
nice -n 19 $PY -B -m cl162.compare u $N/runs/heavy_r > $N/logs/cmp_heavy.json 2>&1
nice -n 19 $PY -B -m cl162.compare clip $N/runs/planted_r $N/runs/planted_r_clip5 > $N/logs/cmp_clip.json 2>&1
echo "compare_rc=\$?" >> $N/stage2.rc
RUN
sha256sum $N/stage2.sh
nohup setsid sh $N/stage2.sh < /dev/null > $N/logs/stage2_wrapper.log 2>&1 &
echo $! > $N/stage2.pid
sleep 20; ps -o pid,stat,args --ppid $(cat $N/stage2.pid) | cut -c1-120; tail -3 $N/logs/planted_r.stderr
echo === end
