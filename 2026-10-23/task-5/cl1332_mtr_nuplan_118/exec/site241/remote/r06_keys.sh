nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
W=/home/thsxw/cl829_mtr_scoring/site_20261225
cd $W/keys
test ! -e keys.log
export PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
setsid nohup taskset -c 0-7 nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -B pkg/test_keys.py $W/keys/test_01 > keys.log 2>&1 < /dev/null &
echo "PID $!"
sleep 30
cut -c1-600 keys.log
echo R06_END
