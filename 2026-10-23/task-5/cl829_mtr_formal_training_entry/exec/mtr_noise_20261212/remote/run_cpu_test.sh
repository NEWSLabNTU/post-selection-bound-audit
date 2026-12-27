nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
set -eu
E=/home/thsxw/mtr_eval_118_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
IN=/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212
date -Is
uptime
cd $E/prod_r1/noise_r1
env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= HOME=$E/home TMPDIR=$E/tmp MPLCONFIGDIR=$E/cache \
  nice -n 19 $PY -B -u test_noise_rows.py $E/tree/label_free_entry/throughput $IN/WINDOWS.jsonl 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 $IN/windows 6 2>&1 | tail -n 20
date -Is
echo CPU_TEST_END
