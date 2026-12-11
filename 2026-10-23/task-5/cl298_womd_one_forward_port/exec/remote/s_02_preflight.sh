nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins; uptime; nproc; free -g | head -2
df -BG /home/thsxw /mnt/evo | tail -2
ls -d /home/thsxw/cl131/cl298* 2>/dev/null; echo "cl298 dirs listed above (none = absent)"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nice -n 19 $PY -c "import numpy, sys, platform; print('numpy', numpy.__version__, 'python', sys.version.split()[0], platform.platform())"
nice -n 19 env OMP_NUM_THREADS=1 $PY -c "import numpy; numpy.show_config()" 2>&1 | head -60
ps -eo user,pid,nlwp,pcpu,rss,etime,args --sort=-pcpu | head -15 | cut -c1-180
cat /proc/cpuinfo | grep "model name" | head -1
