"""Research 11, CL1329. Environment facts on the timing host. Reads no data."""
import ctypes, os, platform, sys
import numpy as np

print('python', sys.version.split()[0], sys.executable)
print('numpy', np.__version__, np.__file__)
print('kernel', platform.release(), platform.machine())
try:
    import torch
    print('torch', torch.__version__, 'threads', torch.get_num_threads())
except Exception as exc:
    print('torch unavailable', type(exc).__name__, exc)
make = ctypes.CDLL(None, use_errno=True).memfd_create
make.argtypes = ctypes.c_char_p, ctypes.c_uint
make.restype = ctypes.c_int
fd = make(b'k11-probe', 3)
print('memfd', fd > 2)
os.close(fd)
try:
    from threadpoolctl import threadpool_info
    for row in threadpool_info():
        print('blas', row.get('internal_api'), row.get('version'), row.get('num_threads'), row.get('filepath'))
except Exception as exc:
    print('threadpoolctl unavailable', type(exc).__name__)
    np.show_config()
