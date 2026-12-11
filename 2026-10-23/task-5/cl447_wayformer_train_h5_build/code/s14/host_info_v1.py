#!/usr/bin/env python3
"""CL447 supplement 14, constraint 1: the build host's record (no data is read).  argv: OUT.json"""
import json
import os
import platform
import sys

import h5py
import numpy
from numpy._core import _multiarray_umath as m

sys.dont_write_bytecode = True
cpu = {}
for line in open('/proc/cpuinfo'):
    k, _, v = line.partition(':')
    if k.strip() in ('model name', 'flags', 'vendor_id') and k.strip() not in cpu:
        cpu[k.strip()] = v.strip()
flags = cpu.pop('flags', '').split()
res = {'schema': 'cl447-s14-host-v1', 'host_address': '10.4.42.241', 'node': platform.node(),
       'kernel': platform.release(), 'machine': platform.machine(), 'libc': ' '.join(platform.libc_ver()),
       'cpu': cpu, 'cpu_count': os.cpu_count(), 'simd_flags': sorted(f for f in flags if 'avx' in f or 'sse' in f or f == 'fma'),
       'has_avx512': any(f.startswith('avx512') for f in flags),
       'python': sys.version.split()[0], 'executable': sys.executable, 'numpy': numpy.__version__,
       'numpy_baseline': list(m.__cpu_baseline__),
       'numpy_dispatch_enabled': [f for f in m.__cpu_dispatch__ if m.__cpu_features__.get(f)],
       'h5py': h5py.__version__, 'hdf5': h5py.version.hdf5_version}
with open(sys.argv[1], 'x') as f:
    json.dump(res, f, indent=1, sort_keys=True)
print(json.dumps(res, sort_keys=True))
