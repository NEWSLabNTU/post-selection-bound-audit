cd /home/thsxw/cl131/cl189_wrappers/src/cl189_cross_seed_wrappers
export CUDA_VISIBLE_DEVICES= TMPDIR=/home/thsxw/cl131/cl189_wrappers/tmp OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=/home/thsxw/cl131/formal_s20261007/code PYTHONHASHSEED=0
export CL189_TOOLS=/home/thsxw/cl131/formal_s20261007/code CL168_TOOLS=/home/thsxw/cl131/formal_s20261007/code CL176_TOOLS=/home/thsxw/cl131/formal_s20261007/code CL189_STAT_INFERENCE=/home/thsxw/cl131/cl168_cross_seed/stat_inference.py CL189_STAT_INFERENCE_CL176=/home/thsxw/cl131/cl168_cross_seed/stat_inference.py CL168_STAT_INFERENCE=/home/thsxw/cl131/cl168_cross_seed/stat_inference.py
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -W ignore -m unittest -v tests.test_wrappers < /dev/null > /home/thsxw/cl131/cl189_wrappers/tests.log 2>&1
echo "tests_rc=$?" > /home/thsxw/cl131/cl189_wrappers/stage.rc
grep -q "^tests_rc=0$" /home/thsxw/cl131/cl189_wrappers/stage.rc || exit 0
/usr/bin/time -v -o /home/thsxw/cl131/cl189_wrappers/real.time nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl131/cl189_wrappers/src/cl189_cross_seed_wrappers/cl189_real_tests.py --src /home/thsxw/cl131/cl189_wrappers/src --work /home/thsxw/cl131/cl189_wrappers/real --out-json /home/thsxw/cl131/cl189_wrappers/REAL_TESTS.json < /dev/null > /home/thsxw/cl131/cl189_wrappers/real.stdout 2> /home/thsxw/cl131/cl189_wrappers/real.stderr
echo "real_rc=$?" >> /home/thsxw/cl131/cl189_wrappers/stage.rc
