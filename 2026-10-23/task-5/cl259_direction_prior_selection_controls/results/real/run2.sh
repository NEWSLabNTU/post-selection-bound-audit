N="/home/thsxw/cl131/cl259_dirprior"
V="/home/thsxw/cl131/cl259_dirprior/v1"
PY="/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
C2="/home/thsxw/cl131/formal_s20261007"
cd $V
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp
date -Iseconds > $N/real/started
/usr/bin/time -v -o $N/real/run.time nice -n 19 env PYTHONPATH=$C2/code $PY -B $V/cl259_run.py run --config $V/config_real.json --out $N/real/out < /dev/null > $N/real/run.stdout 2> $N/real/run.stderr; echo $? > $N/real/run.rc
date -Iseconds > $N/real/done
