import hashlib,importlib.util,json,os,pathlib,sys
import numpy as np
p=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/threadpoolctl.py')
spec=importlib.util.spec_from_file_location('readonly_threadpoolctl',str(p));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
result=dict(executable=sys.executable,numpy_version=np.__version__,environment={k:os.environ.get(k) for k in ['OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS']},numpy_loaded_threadpools=m.threadpool_info(),inspector_path=str(p),inspector_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),inspector_note='Read-only load of pure-Python introspection module; no installation, no sys.path change, no preprocessing rerun',scope='current import probe under the same recorded thread settings; historical threadpool telemetry was not captured')
print('PY39_BLAS_JSON',json.dumps(result),flush=True)
