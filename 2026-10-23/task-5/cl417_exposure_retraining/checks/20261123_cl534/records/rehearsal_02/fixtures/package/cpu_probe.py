"""CL526 (a): the two CPU dispatch variables and the capability torch reports, in the interpreter that will run the entry.  Prints one line."""
import os
import sys

import torch

state = ['%s=%s' % (k, 'set:%r' % os.environ[k] if k in os.environ else 'unset') for k in ('ATEN_CPU_CAPABILITY', 'MKL_CBWR')]
print(' '.join(state + ['cpu_capability=%s' % torch.backends.cpu.get_cpu_capability(), 'torch=%s' % torch.__version__, 'interpreter=%s' % os.path.realpath(sys.executable)]))
