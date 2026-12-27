"""Print the PC interpreter and numpy version (for the synthetic walk only)."""
import sys
print(sys.version.split()[0], sys.executable)
try:
    import numpy
    print('numpy', numpy.__version__, numpy.__file__)
except Exception as e:
    print('numpy missing', type(e).__name__)
for name in ('scipy', 'torch'):
    try:
        __import__(name)
        print(name, 'present')
    except Exception as e:
        print(name, 'missing', type(e).__name__)
