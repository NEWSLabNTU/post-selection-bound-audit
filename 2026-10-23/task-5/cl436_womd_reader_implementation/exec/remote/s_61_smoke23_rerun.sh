R=/home/thsxw/cl436_womd_reader; D=$R/smoke_23
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D:$D/cl298:$D/frozen:$V12
cd $D && sed -i 's/sort_keys=True, default=str/sort_keys=False, default=str/' smoke.py
nice -n 19 ionice -c2 -n7 $PY -B $D/smoke.py $D/work2 2>&1 | tail -c 12000
