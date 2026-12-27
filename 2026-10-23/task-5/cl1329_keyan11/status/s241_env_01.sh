# Read-only: versions of the interpreter that the DenseTNT K6 entry uses on 241. Writes nothing.
/usr/bin/python3 -I -B - <<'PY'
import sys, platform
import numpy
print('python', sys.version.split()[0], sys.executable)
print('numpy', numpy.__version__, numpy.__file__)
print('kernel', platform.release())
try:
    import torch
    print('torch', torch.__version__, 'matmul_precision_setting', hasattr(torch, 'set_float32_matmul_precision'))
except Exception as exc:
    print('torch unavailable', type(exc).__name__)
numpy.show_config()
PY
grep -m1 '^model name' /proc/cpuinfo
ls -l /etc/alternatives/libblas.so.3-x86_64-linux-gnu /etc/alternatives/liblapack.so.3-x86_64-linux-gnu 2>&1
