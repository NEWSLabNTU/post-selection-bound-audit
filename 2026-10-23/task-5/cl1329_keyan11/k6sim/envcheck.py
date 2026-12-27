"""Research 11, CL1329. Print interpreter, numpy and torch versions. Reads no data."""
import sys
import numpy
try:
    import torch
    print(sys.executable, sys.version.split()[0], 'numpy', numpy.__version__, 'torch', torch.__version__,
          hasattr(torch, 'set_float32_matmul_precision'))
except Exception as exc:
    print(sys.executable, 'numpy', numpy.__version__, 'torch unavailable', type(exc).__name__)
