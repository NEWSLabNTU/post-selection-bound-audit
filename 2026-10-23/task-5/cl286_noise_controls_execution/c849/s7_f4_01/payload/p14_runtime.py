"""Attach the synthetic teacher and fault schedule to the native transport process."""
import base64
import hashlib
import json
import os
import sys
import time
from pathlib import Path
from multiprocessing.process import BaseProcess
from p14_common import approval, enforce_resources, install_io_guard

ROOT = Path(__file__).resolve().parent
install_io_guard(ROOT)
from cl822_scope import install_scope
install_scope(ROOT)
sys.path.insert(0, str(ROOT/'amendment04'))

def install():
    launching='--transport-op' in sys.argv and sys.argv[sys.argv.index('--transport-op')+1]=='launch'
    approval(starting=launching)
    cfg=json.loads((ROOT/'amendment04/config.json').read_bytes())
    enforce_resources(cfg)
    os.environ['CL286_CROSS_SCORER']=cfg['paths']['cross_scorer']
    import h5py
    def deny(*args,**kwargs):
        raise AssertionError('real HDF5/H5Truth forbidden in synthetic scope')
    h5py.File=deny
    import cl286_truth as T
    sys.path.insert(0,cfg['paths']['cl131_root'])
    from cl131 import scoring
    scoring.H5Truth=deny
    from p14_roles import make_roles
    from p14_writer import wrapped
    from f4_hooks import install as install_faults
    native_run=T.run_truth_stage
    native_argv=T.detached_argv
    def synthetic(*args,**kwargs):
        kwargs['create_roles']=make_roles
        return native_run(*args,**kwargs)
    def detached(*args,**kwargs):
        argv=native_argv(*args,**kwargs)
        if Path(argv[2]) != ROOT/'amendment04/cl286_truth.py':
            raise ValueError('detached entry differs')
        argv[2]=str(ROOT/'p14_entry.py')
        return argv
    T.run_truth_stage=synthetic
    native_writer=T.persist_raw_gains
    def write_raw(*args,**kwargs):
        return wrapped(native_writer,*args,**kwargs)
    T.persist_raw_gains=write_raw
    T.detached_argv=detached
    original=BaseProcess.start
    def start(process,*args,**kwargs):
        if getattr(process._target,'__name__','')=='run_role':
            row=dict(role=process._args[3],at=time.time(),pid=os.getpid(),path_sha256=hashlib.sha256(json.dumps(sys.path).encode()).hexdigest())
            with (ROOT/'ROLE_SPAWNS.jsonl').open('a',encoding='utf-8') as stream:
                stream.write(json.dumps(row)+'\n')
        return original(process,*args,**kwargs)
    BaseProcess.start=start
    install_faults(T,ROOT)
    return T
