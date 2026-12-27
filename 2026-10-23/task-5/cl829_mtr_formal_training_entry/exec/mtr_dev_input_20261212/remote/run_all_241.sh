nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -u
umask 077
D=/home/thsxw/cl829_mtr_dev_input_20261212
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
A=$(df -B1 --output=avail /home/thsxw | tail -1); echo avail $A
[ "$A" -gt 60000000000 ] || { echo STOP_LOW_SPACE; exit 9; }
cd $D
test ! -e all_01 || { echo EXISTS; exit 9; }
E="env -i HOME=$D PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1"
date -Is
setsid $E nice -n 19 $P -s -B package_r1/tools/build_dev_inputs.py run --facts package_r1/FACTS.json --facts-sha256 011814d93db1290eec0b88fef79832be92529607fa927b62de3c48cac3c9b0d8 --registration package_r1/BUILD_REGISTRATION.json --registration-sha256 3684806cbe4749a42ea4e16eb31300572efaef88e708ce2512f68f45ccac8e8c --select all --out all_01 --workers 6 > all_01_stdout.txt 2>&1 < /dev/null &
sleep 20
cat all_01_stdout.txt; wc -l all_01/WINDOWS.jsonl; du -sb all_01; uptime
echo STARTED_ALL
