set -u
date -Iseconds; uptime
W=/home/thsxw/cl131/cl1005_multiobj
test -e $W && { echo "STOP: $W exists"; exit 3; }
mkdir -p $W/probe $W/work/mpl
echo "__B64__" | base64 -d > $W/probe/cpu_speed_probe.py
sha256sum $W/probe/cpu_speed_probe.py
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export PYTHONPATH=/home/thsxw/cl131/formal_s20261007/code MPLCONFIGDIR=$W/work/mpl CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=8 MKL_NUM_THREADS=8
cd $W/probe
timeout 900 nice -n 19 $PY -B cpu_speed_probe.py 8 < /dev/null 2>&1 | tail -20
echo "rc=$?"
date -Iseconds
echo === end
