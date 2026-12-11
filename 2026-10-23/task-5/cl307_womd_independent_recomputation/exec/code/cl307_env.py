"""CL307 generic environment / numerical-contract manifest (no study code, no data access).

Imported by the reference, the port observer and the adjudicator so that each new process records the same facts:
interpreter, loaded shared objects (path + SHA-256), BLAS/LAPACK threadpools (library, core type, threads), NumPy SIMD
dispatch per ufunc, CPU features, rounding mode, subnormal behaviour, thread environment, affinity and process limits.
Also: process hardening (no core dump) and the alignment class of an array operand.
"""
import ctypes
import ctypes.util
import hashlib
import os
import platform
import struct
import sys

THREAD_ENV = ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS',
              'OMP_DYNAMIC', 'OMP_NESTED', 'OMP_MAX_ACTIVE_LEVELS', 'PYTHONHASHSEED', 'PYTHONDONTWRITEBYTECODE')
UFUNCS = ('add', 'subtract', 'multiply', 'divide', 'true_divide', 'sqrt', 'hypot', 'absolute', 'maximum', 'minimum',
          'square', 'sign', 'isfinite', 'greater', 'less', 'equal', 'floor', 'power')


def harden():
    """No core dump for this process (prctl PR_SET_DUMPABLE 0) and RLIMIT_CORE 0.  Returns what was applied."""
    out = {}
    try:
        import resource
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        out['rlimit_core'] = list(resource.getrlimit(resource.RLIMIT_CORE))
    except Exception as e:  # pragma: no cover - non-Linux
        out['rlimit_core'] = 'unavailable: %s' % type(e).__name__
    try:
        libc = ctypes.CDLL(ctypes.util.find_library('c') or 'libc.so.6', use_errno=True)
        PR_SET_DUMPABLE, PR_GET_DUMPABLE = 4, 3
        libc.prctl(PR_SET_DUMPABLE, 0, 0, 0, 0)
        out['dumpable'] = int(libc.prctl(PR_GET_DUMPABLE, 0, 0, 0, 0))
    except Exception as e:  # pragma: no cover - non-Linux
        out['dumpable'] = 'unavailable: %s' % type(e).__name__
    return out


def _sha_file(p):
    h = hashlib.sha256()
    try:
        with open(p, 'rb') as f:
            for b in iter(lambda: f.read(1 << 22), b''):
                h.update(b)
        return h.hexdigest()
    except OSError as e:
        return 'unreadable: %s' % type(e).__name__


def loaded_objects():
    """Shared objects mapped into this process (Linux /proc/self/maps; read before hardening)."""
    seen = []
    try:
        with open('/proc/self/maps') as f:
            for line in f:
                parts = line.split()
                if len(parts) >= 6 and parts[5].startswith('/') and ('.so' in parts[5]) and parts[5] not in seen:
                    seen.append(parts[5])
    except OSError:
        return None
    keep = [p for p in seen if any(t in p for t in ('numpy', 'openblas', 'python3', 'libm.', 'libc.', 'libgfortran',
                                                      'libquadmath', 'libgomp', 'scipy', 'libstdc', 'libgcc'))]
    return {p: _sha_file(p) for p in sorted(keep)}


def fp_state():
    out = {'byteorder': sys.byteorder, 'float_info_mant_dig': sys.float_info.mant_dig, 'float_repr_style': sys.float_repr_style}
    try:
        libm = ctypes.CDLL(ctypes.util.find_library('m') or 'libm.so.6')
        r = int(libm.fegetround())
        out['fegetround'] = r
        out['round_to_nearest'] = (r == 0)          # FE_TONEAREST = 0 on x86-64 glibc
    except Exception as e:  # pragma: no cover
        out['fegetround'] = 'unavailable: %s' % type(e).__name__
    import numpy as np
    tiny = np.float64(5e-324)
    out['subnormal_preserved_numpy'] = bool(float(tiny * np.float64(1.0)) == 5e-324 and float(np.float64(2.2250738585072014e-308) / 4) > 0)
    out['subnormal_preserved_python'] = bool(5e-324 * 1.0 > 0)
    a = np.array([1.0 + 2.0 ** -52, 1.0], dtype=np.float64)
    out['ties_even_probe'] = struct.pack('<d', float(a[0] + 2.0 ** -53)).hex()     # 1+2^-52 + 2^-53 -> ties to even
    out['signed_zero_probe'] = struct.pack('<d', float(np.float64(-0.0) + 0.0)).hex()
    return out


def numpy_dispatch(np):
    out = {}
    try:
        from numpy.lib import introspect
        info = introspect.opt_func_info(func_name='|'.join(UFUNCS), signature='float64|bool|int64')
        out['opt_func_info'] = info
    except Exception as e:
        out['opt_func_info'] = 'unavailable: %s' % type(e).__name__
    try:
        from numpy._core._multiarray_umath import __cpu_features__ as cf, __cpu_baseline__ as cb, __cpu_dispatch__ as cd
        out['cpu_features_true'] = sorted(k for k, v in cf.items() if v)
        out['cpu_baseline'] = list(cb)
        out['cpu_dispatch'] = list(cd)
    except Exception as e:
        out['cpu_features'] = 'unavailable: %s' % type(e).__name__
    return out


def threadpools():
    try:
        from threadpoolctl import threadpool_info
        return [{k: v for k, v in d.items()} for d in threadpool_info()]
    except Exception as e:
        return 'unavailable: %s' % type(e).__name__


def manifest(role):
    import numpy as np
    m = {'role': role, 'python': sys.version, 'executable': os.path.realpath(sys.executable),
         'executable_sha256': _sha_file(os.path.realpath(sys.executable)), 'platform': platform.platform(),
         'machine': platform.machine(), 'maxsize': sys.maxsize, 'flags': {k: getattr(sys.flags, k) for k in
                                                                        ('dont_write_bytecode', 'isolated', 'no_user_site', 'hash_randomization')},
         'numpy': np.__version__, 'numpy_file': np.__file__, 'env': {k: os.environ.get(k) for k in THREAD_ENV},
         'pid_ns_pid': os.getpid()}
    try:
        m['affinity'] = sorted(os.sched_getaffinity(0))
    except Exception:
        m['affinity'] = None
    try:
        m['nice'] = os.nice(0)
        m['sched_policy'] = os.sched_getscheduler(0)
    except Exception:
        pass
    m['threadpools'] = threadpools()
    m['numpy_dispatch'] = numpy_dispatch(np)
    m['fp'] = fp_state()
    m['loaded_objects'] = loaded_objects()
    try:
        import resource
        m['rlimits'] = {k: list(resource.getrlimit(getattr(resource, k))) for k in ('RLIMIT_CORE', 'RLIMIT_AS', 'RLIMIT_MEMLOCK', 'RLIMIT_NOFILE')}
    except Exception:
        m['rlimits'] = None
    return m


def comparable(m):
    """The part of a manifest that must match between the two new calculations (not role / pid / timing)."""
    keep = {k: m.get(k) for k in ('python', 'executable', 'executable_sha256', 'machine', 'maxsize', 'numpy', 'numpy_file',
                                  'env', 'threadpools', 'numpy_dispatch', 'fp', 'loaded_objects', 'affinity')}
    tp = keep.get('threadpools')
    if isinstance(tp, list):
        keep['threadpools'] = sorted(({k: d.get(k) for k in ('user_api', 'internal_api', 'version', 'num_threads',
                                                             'threading_layer', 'architecture', 'filepath', 'prefix')}
                                      for d in tp), key=lambda d: str(d.get('filepath')))
    lo = keep.get('loaded_objects')
    if isinstance(lo, dict):   # the port additionally imports nothing compiled; compare the numerical libraries only
        keep['loaded_objects'] = {p: h for p, h in lo.items() if any(t in p for t in ('numpy', 'openblas', 'libm.', 'libgfortran',
                                                                                         'libquadmath', 'libgomp'))}
    return keep


def align_class(a):
    """Alignment facts of an array operand: data pointer residue mod 64, flags, strides, offset from its base."""
    import numpy as np
    a = np.asarray(a)
    p = a.__array_interface__['data'][0]
    base = a.base if a.base is not None else a
    try:
        bp = np.asarray(base).__array_interface__['data'][0]
    except Exception:
        bp = p
    return {'mod64': p % 64, 'mod16': p % 16, 'C': bool(a.flags.c_contiguous), 'F': bool(a.flags.f_contiguous),
            'aligned': bool(a.flags.aligned), 'strides': list(a.strides), 'shape': list(a.shape), 'dtype': a.dtype.str,
            'view_offset': int(p - bp)}
