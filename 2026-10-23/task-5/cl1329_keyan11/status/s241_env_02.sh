# Read-only: which interpreter the running DenseTNT K6 a02 process uses on 241, and its versions.
set +e
P=531296
E=$(readlink /proc/$P/exe)
echo "exe $E"
tr '\0' '\n' < /proc/$P/cmdline | head -n 8 | cut -c1-200
grep -E '^(Threads|VmRSS|VmHWM):' /proc/$P/status
tr '\0' '\n' < /proc/$P/environ 2>/dev/null | grep -E '^(OMP_NUM_THREADS|OPENBLAS_NUM_THREADS|MKL_NUM_THREADS|CUDA_VISIBLE_DEVICES|PYTHONPATH|LD_LIBRARY_PATH)=' | cut -c1-300
grep -E 'libopenblas|libblas|libmkl|libtorch_cpu|libgomp|libiomp' /proc/$P/maps | awk '{print $6}' | sort -u
if test -x "$E"; then
"$E" -I -B - <<'PY'
import sys
import numpy
print('python', sys.version.split()[0], sys.executable)
print('numpy', numpy.__version__, numpy.__file__)
try:
    import torch
    print('torch', torch.__version__, 'matmul_precision_setting', hasattr(torch, 'set_float32_matmul_precision'))
except Exception as exc:
    print('torch unavailable', type(exc).__name__)
PY
fi
exit 0
