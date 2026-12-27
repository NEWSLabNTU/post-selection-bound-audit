# 118, own folder, synthetic only: step time of the three network trainings a02 ran. About one minute, 8 threads.
date -Is
cat /proc/loadavg
nproc
grep MemAvailable /proc/meminfo
env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 nice -n 5 timeout 240 \
  /home/thsxw/cl820/venv/bin/python -I -B /home/thsxw/k11_k6_a03/trainstep_01/trainstep_01.py \
  /home/thsxw/k11_k6sim/treeA/cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/cl162/core.py 200
date -Is
