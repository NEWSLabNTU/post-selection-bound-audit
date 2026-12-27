nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
set -eu
E=/home/thsxw/mtr_eval_118_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
IN=/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212
date -Is
uptime
free -g | sed -n 2p
cd $E/prod_r1/noise_all_r1
test ! -e RUN.log
setsid nohup env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= HOME=$E/home TMPDIR=$E/tmp MPLCONFIGDIR=$E/cache \
  nice -n 19 $PY -B -u test_noise_rows_all.py $E/tree/label_free_entry/throughput $IN/WINDOWS.jsonl 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 $IN/windows 8 ROWS.jsonl > RUN.log 2>&1 < /dev/null &
echo "NOISE_ALL_PID $!"
sleep 75
tail -n 5 RUN.log
echo START_DONE
