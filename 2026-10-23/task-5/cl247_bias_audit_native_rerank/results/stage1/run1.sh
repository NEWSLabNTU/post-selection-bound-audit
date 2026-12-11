N="/home/thsxw/cl131/cl247_bias"
V="/home/thsxw/cl131/cl247_bias/v2"
PY="/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
C2="/home/thsxw/cl131/formal_s20261007"
V12="/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code"
cd $V
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp
date -Iseconds > stage1.started
nice -n 19 env PYTHONPATH=$V12 $PY -B -m unittest -v tests.test_cl247 < /dev/null > tests.log 2>&1; echo $? > tests.rc
[ "$(cat tests.rc)" = 0 ] || { date -Iseconds > stage1.done; exit 0; }
/usr/bin/time -v -o replay.time nice -n 19 env PYTHONPATH=$C2/code $PY -B cl247_run.py replay --config config_real.json --out $V/replay_out < /dev/null > replay.stdout 2> replay.stderr; echo $? > replay.rc
[ "$(cat replay.rc)" = 0 ] || { date -Iseconds > stage1.done; exit 0; }
/usr/bin/time -v -o dry.time nice -n 19 env PYTHONPATH=$C2/code $PY -B cl247_run.py run --config config_dry.json --out $V/dry_out < /dev/null > dry.stdout 2> dry.stderr; echo $? > dry.rc
date -Iseconds > stage1.done
