cd /home/thsxw/cl131/cl183_seed1
export CUDA_VISIBLE_DEVICES= TMPDIR=/home/thsxw/cl131/cl183_seed1/tmp OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONHASHSEED=0 PYTHONPATH=/home/thsxw/cl131/formal_s20261007/code
echo "start=$(date -Iseconds)" > /home/thsxw/cl131/cl183_seed1/stage.rc
/usr/bin/time -v -o /home/thsxw/cl131/cl183_seed1/driver.time nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl131/cl183_seed1/src/cl183_seed1_cross_seed_and_slices/cl183_driver.py /home/thsxw/cl131/cl183_seed1 /home/thsxw/cl131/cl183_seed1/src < /dev/null > /home/thsxw/cl131/cl183_seed1/driver.stdout 2> /home/thsxw/cl131/cl183_seed1/driver.stderr
echo "driver_rc=$?" >> /home/thsxw/cl131/cl183_seed1/stage.rc
echo "end=$(date -Iseconds)" >> /home/thsxw/cl131/cl183_seed1/stage.rc
