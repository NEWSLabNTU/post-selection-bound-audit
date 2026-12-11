import contextlib,hashlib,importlib,io,json,os,pathlib,sys
import numpy as np
result=dict(executable=sys.executable,python=sys.version,numpy_version=np.__version__,numpy_path=np.__file__,environment={k:os.environ.get(k) for k in ['OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','NUMEXPR_NUM_THREADS','PYTHONHASHSEED']},scope='current read-only import probe under recorded run settings; not historical per-process telemetry')
try:
    import threadpoolctl
    result['numpy_loaded_threadpools']=threadpoolctl.threadpool_info()
except ImportError as exc:result['threadpoolctl_error']=str(exc)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):np.__config__.show()
result['numpy_build_config']=buf.getvalue()
try:
    import scipy.linalg
    if 'threadpoolctl' in sys.modules:result['after_scipy_threadpools']=threadpoolctl.threadpool_info()
except ImportError as exc:result['scipy_import_error']=str(exc)
print('BLAS_PROBE_JSON',json.dumps(result),flush=True)
