nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
date -Iseconds
W=/mnt/disk1/thsxw/cl417_exposure/p1/work2
mkdir -m 0755 $W || { echo "STOP: $W exists"; exit 3; }
@@FILE T8_ROOTS_V3.json /mnt/disk1/thsxw/cl417_exposure/p1/work2/T8_ROOTS_V3.json
@@FILE train_pool_v2_recordings.csv /mnt/disk1/thsxw/cl417_exposure/p1/work2/train_pool_v2_recordings.csv
@@FILE DELETION_SETS.json /mnt/disk1/thsxw/cl417_exposure/p1/work2/DELETION_SETS.json
@@FILE p1_index.py /mnt/disk1/thsxw/cl417_exposure/p1/work2/p1_index.py
cd $W
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 nohup setsid nice -n 19 ionice -c2 -n7 $PY -B -I p1_index.py $W > $W/p1.out 2> $W/p1.err < /dev/null &
sleep 3
echo "launched pid=$(pgrep -u thsxw -f 'p1_index.py' | head -3 | tr '\n' ' ')"
head -c 2000 $W/p1.out; head -c 2000 $W/p1.err
