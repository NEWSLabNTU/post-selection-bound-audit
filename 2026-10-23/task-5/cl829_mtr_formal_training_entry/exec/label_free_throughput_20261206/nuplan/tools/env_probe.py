"""Local tooling probe: which interpreter, numpy and torch versions the PC rehearsal would use."""
import sys
print('python', sys.version.split()[0], sys.executable)
for name in ('numpy', 'torch'):
    try:
        m = __import__(name)
        print(name, m.__version__, getattr(m, '__file__', None))
    except Exception as exc:  # report, do not hide
        print(name, 'IMPORT_FAILED', repr(exc))
