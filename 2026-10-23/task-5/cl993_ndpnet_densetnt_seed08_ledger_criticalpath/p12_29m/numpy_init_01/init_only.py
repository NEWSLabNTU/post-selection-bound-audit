"""29M r2. Separate software load only, followed by the unmodified original verifier."""
import hashlib
import os
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parent
T5 = HERE.parents[2]
SCRIPT = ORIGINAL / 'verify_m.py'
EXPECTED = 'c3279501f6535ffe65fdb4d6b1e4e7d0bfb2b0a612d15e70c8c519c2226ba4e3'


def check(what, got, expected):
    print(what, 'observed=', got, 'expected=', expected, flush=True)
    if got != expected:
        raise RuntimeError(what)


def original(stage):
    check('original-'+stage,hashlib.sha256(SCRIPT.read_bytes()).hexdigest(),EXPECTED)


def start():
    original('before')
    check('python',sys.version_info[:3],(3,12,14))
    check('executable',Path(sys.executable).resolve(),(T5/'cl_mainline_coord_resume_20261226/takeover/p12_dt_runtime_29m/py312/Scripts/python.exe').resolve())
    # Original verifier lines 10-12, applied before NumPy initializes its runtime.
    for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS'):
        os.environ[key] = '1'
    sys.pycache_prefix = str(ORIGINAL / 'unused-local-cache')
    import numpy.ma as ma
    np = sys.modules['numpy']
    check('numpy-version',np.__version__,'2.3.5')
    check('numpy-ma-identity',ma is sys.modules['numpy.ma'] and ma is np.ma, True)
    package = Path(sys.base_prefix) / 'Lib' / 'site-packages' / 'numpy'
    check('numpy-origin',Path(np.__file__).resolve(),(package/'__init__.py').resolve())
    check('numpy-ma-origin',Path(ma.__file__).resolve(),(package/'ma'/'__init__.py').resolve())
    check('no-business-imports',tuple(k for k in ('dense_m','fixture_m','verify_m','worlds_i','r9_input')
                                     if k in sys.modules),())
    original('entry')
    print('SOFTWARE LOAD COMPLETE. ORIGINAL ENTRY',flush=True)
    try:
        runpy.run_path(str(SCRIPT),run_name='__main__')
    finally:
        original('after')


if __name__=='__main__':
    start()
