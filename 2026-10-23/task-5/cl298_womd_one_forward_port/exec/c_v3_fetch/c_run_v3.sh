N="/home/thsxw/cl131/cl298_womd_port"
V="/home/thsxw/cl131/cl298_womd_port/v3"
PY="/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
C2="/home/thsxw/cl131/formal_s20261007"
V12="/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code"
cd $V
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$C2/code:$V12
date -Ins > $N/c_run_v3.started
/usr/bin/time -v -o $N/c_run_v3.time nice -n 19 ionice -c3 $PY -B $V/cl298_c.py run --config $V/config_c.json --out $N/c_run_v3 < /dev/null > $N/c_run_v3.stdout 2> $N/c_run_v3.stderr; echo $? > $N/c_run_v3.rc
date -Ins > $N/c_run_v3.done
