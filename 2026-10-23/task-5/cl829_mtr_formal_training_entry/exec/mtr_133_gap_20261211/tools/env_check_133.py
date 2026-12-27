"""CL1017-07: report the unpacked runtime's versions on 133 without touching the GPU (run with CUDA_VISIBLE_DEVICES empty)."""
import sys

import numpy
import torch

ok = (torch.__version__, torch.version.cuda) == ("2.11.0+cu128", "12.8")
print("RUNTIME_VERSIONS", sys.version.split()[0], torch.__version__, torch.version.cuda, numpy.__version__,
      "match" if ok else "differ", flush=True)
sys.exit(0 if ok else 3)
