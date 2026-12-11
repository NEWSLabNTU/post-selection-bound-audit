date -Iseconds
N=/home/thsxw/cl131/policy_pipeline_v1_0
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd $N/code
test -e $N/runs/smoke && { echo "STOP smoke exists"; exit 3; }
export CUDA_VISIBLE_DEVICES= TMPDIR=$N/tmp OMP_NUM_THREADS=8 MKL_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8
/usr/bin/time -v -o $N/logs/smoke.time nice -n 19 $PY -B -m cl162.run_pipeline --matched $N/code/inputs/development_v2_matched_recordings.csv --stat-inference $N/code/inputs/stat_inference.py --features $N/features --labels $N/labels/planted --budgets 2,3,4 --threads 8 --device cpu --out $N/runs/smoke --timing $N/logs/smoke.timing.json < /dev/null > $N/logs/smoke.stdout 2> $N/logs/smoke.stderr
echo "smoke_rc=$?"
tail -30 $N/logs/smoke.stderr
grep -E "Elapsed|Maximum resident" $N/logs/smoke.time
ls -la $N/runs/smoke $N/runs/smoke/* | head -60
$PY -B -m cl162.compare u $N/runs/smoke 2>&1 | head -80
date -Iseconds
echo === end
