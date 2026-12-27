import sys, numpy
print(sys.version, numpy.__version__)
for k in ('google.protobuf', 'h5py', 'scipy', 'metadrive', 'tensorflow'):
    try:
        m = __import__(k, fromlist=['x']); print(k, getattr(m, '__version__', '?'), m.__file__)
    except Exception as e:
        print(k, type(e).__name__, e)
print(sys.path)
