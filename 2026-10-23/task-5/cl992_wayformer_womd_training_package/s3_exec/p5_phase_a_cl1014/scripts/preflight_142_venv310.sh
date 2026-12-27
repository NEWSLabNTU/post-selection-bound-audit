# CL1014-03 step 1, 142 read-only: GPU state, and whether the training writer's interpreter can import h5py/numpy.
set -u
export LC_ALL=C
echo "CLOCK $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
ls -l /home/thsxw/cl464/venv310/bin/python
readlink -f /home/thsxw/cl464/venv310/bin/python
/home/thsxw/cl464/venv310/bin/python -I -B -c "import sys, numpy, h5py; print('PY', sys.version.split()[0], 'numpy', numpy.__version__, 'h5py', h5py.__version__)"
echo "RC $?"
