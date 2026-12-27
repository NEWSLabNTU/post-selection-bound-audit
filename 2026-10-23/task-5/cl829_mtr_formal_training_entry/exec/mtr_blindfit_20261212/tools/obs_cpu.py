"""Full entry (launch wrapper, supervisor, worker, seal, receipt) on stand-in labels, CPU only.  The driver is the entry's own
tests/obs_driver.py; only its runtime() is replaced so that no card is touched.  usage: obs_cpu.py CODE WORK FIXTURE ..."""
import os
import sys

CODE = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(CODE, 'tests'))
import numpy
import obs_driver as D
import torch

KILLING = ('F10', 'F13', 'F14', 'F17', 'F18', 'F19')
if not sys.argv[3:] or any(f.startswith(KILLING) for f in sys.argv[3:]):
    sys.exit('name the fixtures; those that kill or crash a process are not run here')
D.runtime = lambda: {'threads': 2, 'device': 'cpu', 'device_name': 'cpu', 'cuda_visible_devices': '', 'cublas_workspace_config': ':4096:8',
                     'torch': torch.__version__, 'cuda': str(torch.version.cuda), 'numpy': numpy.__version__}
sys.exit(D.main(sys.argv))
