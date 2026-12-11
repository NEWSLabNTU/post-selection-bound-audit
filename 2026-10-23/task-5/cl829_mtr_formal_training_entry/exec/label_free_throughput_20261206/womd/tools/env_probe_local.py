"""Print local package availability for the stand-in rehearsal (tooling only)."""
import importlib
import sys

print('python', sys.version.split()[0], sys.executable)
for name in ('numpy', 'h5py', 'torch', 'omegaconf'):
    try:
        m = importlib.import_module(name)
        print(name, getattr(m, '__version__', '?'))
    except Exception as exc:
        print(name, 'MISSING', type(exc).__name__)
