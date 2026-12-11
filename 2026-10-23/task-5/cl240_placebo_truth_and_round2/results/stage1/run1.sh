N="/home/thsxw/cl131/cl240_placebo"
PY="/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
C2="/home/thsxw/cl131/formal_s20261007"
S151="/home/thsxw/cl131/cl151_scoring"
S152="/home/thsxw/cl131/cl152_desc"
CODE="/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code"
F="/home/thsxw/cl131/policy_pipeline_v1_0/features"
T="/home/thsxw/cl131/cl183_seed1/table_real"
U="/home/thsxw/cl131/policy_real_cl231/unlock/REAL_LABEL_UNLOCK_v1.json"
R="/home/thsxw/cl131/policy_real_cl231/runs/own"
cd $N/v1
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp
date -Iseconds > stage1.started
env CL240_SCORER=$S151/cl100_f3_scorer CL240_STAT_INFERENCE=$S152/stat_inference.py nice -n 19 $PY -B -m unittest -v tests.test_cl240 tests.test_driver < /dev/null > tests.log 2>&1; echo $? > tests.rc
[ "$(cat tests.rc)" = 0 ] || { date -Iseconds > stage1.done; exit 0; }
/usr/bin/time -v -o ac.time nice -n 19 $PY -B cl240_ac.py --code $CODE --features $F --table $T --unlock $U --runs $R --out $N/v1/ac_out --expect ac_expect.json < /dev/null > ac.stdout 2> ac.stderr; echo $? > ac.rc
[ "$(cat ac.rc)" = 0 ] || { date -Iseconds > stage1.done; exit 0; }
/usr/bin/time -v -o dry.time nice -n 19 env PYTHONPATH=$C2/code $PY -B cl240_run.py run --config config_dry.json --out $N/v1/dry_out < /dev/null > dry.stdout 2> dry.stderr; echo $? > dry.rc
date -Iseconds > stage1.done
